"""
Semantic Merger Module for Maktoob
Uses sentence embeddings to intelligently combine outputs from multiple models.
IMPROVED VERSION: Better coherence and flow
"""

from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict
import re

class SemanticMerger:
    """Combines multiple text outputs using semantic similarity and weighted averaging."""
    
    def __init__(self):
        print("Loading semantic model: paraphrase-multilingual-MiniLM-L12-v2...")
        self.semantic_model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
        self.weights = {
            "aragpt2": 0.6,  # Increased weight for AraGPT2 (primary)
            "gpt2": 0.25,    
            "mt5": 0.15      
        }
        print("Semantic model loaded successfully!")
    
    def _split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        if not text:
            return []
        # Split by Arabic sentence markers
        sentences = re.split(r'[.!?؟]\s+', text)
        # Filter out empty sentences and clean
        sentences = [s.strip() + '.' for s in sentences if s.strip() and len(s.strip()) > 3]
        return sentences
    
    def _get_embeddings(self, sentences: List[str]) -> np.ndarray:
        """Get embeddings for a list of sentences."""
        if not sentences:
            return np.array([])
        return self.semantic_model.encode(sentences, show_progress_bar=False)
    
    def _find_best_sentence_sequence(self, sentences: List[str], embeddings: np.ndarray, 
                                     start_idx: int = None) -> List[int]:
        """Find the best sequence of sentences that flow well together."""
        if len(sentences) <= 1:
            return list(range(len(sentences)))
        
        if start_idx is None:
            # Find the best starting sentence (highest semantic centrality)
            centroid = np.mean(embeddings, axis=0)
            similarities = [cosine_similarity([emb], [centroid])[0][0] for emb in embeddings]
            start_idx = similarities.index(max(similarities))
        
        sequence = [start_idx]
        remaining = set(range(len(sentences))) - {start_idx}
        
        current_emb = embeddings[start_idx]
        
        # Greedily select next sentences that are semantically similar
        while remaining:
            best_next = None
            best_sim = -1
            
            for idx in remaining:
                sim = cosine_similarity([current_emb], [embeddings[idx]])[0][0]
                if sim > best_sim:
                    best_sim = sim
                    best_next = idx
            
            if best_next is not None and best_sim > 0.5:  # Minimum similarity threshold
                sequence.append(best_next)
                remaining.remove(best_next)
                current_emb = embeddings[best_next]
            else:
                # If no good continuation, add remaining sentences in order
                sequence.extend(sorted(remaining))
                break
        
        return sequence
    
    def _deduplicate_by_embedding(self, sentences: List[str], embeddings: np.ndarray, threshold: float = 0.88) -> List[int]:
        """Return indices of sentences after removing near-duplicates via cosine similarity."""
        kept_indices = []
        for i, emb in enumerate(embeddings):
            is_duplicate = False
            for idx in kept_indices:
                sim = cosine_similarity([emb], [embeddings[idx]])[0][0]
                if sim >= threshold:
                    is_duplicate = True
                    break
            if not is_duplicate:
                kept_indices.append(i)
        return kept_indices

    def _merge_sentences_intelligently(self, candidates: List[tuple], keywords: List[str]) -> str:
        """Merge sentences using semantic similarity, keyword grounding, and weights.
        IMPROVED: Better coherence by prioritizing flow and primary model output.
        
        Args:
            candidates: List of (sentence, weight, model_name, pos) tuples
            keywords: List of input keywords for grounding and scoring
        Returns:
            Merged paragraph
        """
        if not candidates:
            return ""

        # Separate by model - prioritize AraGPT2 sentences
        aragpt2_sentences = [(s, w, m, p) for s, w, m, p in candidates if m == "aragpt2"]
        other_sentences = [(s, w, m, p) for s, w, m, p in candidates if m != "aragpt2"]
        
        # Filter and score sentences
        arabic_kw = [kw.strip() for kw in keywords or []]
        arabic_pattern = re.compile(r"[\u0600-\u06FF]")
        
        def is_valid_sentence(sent):
            words = sent.split()
            return (len(words) >= 5 and 
                    arabic_pattern.search(sent) and
                    not any(instr in sent for instr in ['يرجى', 'يجب', 'تأكد', 'اكتب', 'أنشئ']))
        
        # Score sentences
        scored_sentences = []
        for sent, w, m, p in candidates:
            if not is_valid_sentence(sent):
                continue
            
            keyword_score = 0.0
            if arabic_kw:
                keyword_score = sum(1.5 if kw in sent else 0 for kw in arabic_kw) / len(arabic_kw)
            
            model_bonus = 0.3 if m == "aragpt2" else 0.1  # Strong preference for AraGPT2
            position_bonus = 0.2 if (m == "aragpt2" and p <= 2) else 0.0
            
            total_score = (w * 0.4) + (keyword_score * 0.4) + model_bonus + position_bonus
            scored_sentences.append((total_score, sent, m, p))
        
        # Sort by score and take top sentences
        scored_sentences.sort(reverse=True, key=lambda x: x[0])
        
        # Get top 3-5 sentences (prioritize AraGPT2)
        selected_sentences = []
        aragpt2_count = 0
        
        for score, sent, model, pos in scored_sentences[:8]:  # Consider top 8
            if model == "aragpt2" and aragpt2_count < 3:
                selected_sentences.append((sent, model))
                aragpt2_count += 1
            elif model != "aragpt2" and len(selected_sentences) - aragpt2_count < 2:
                selected_sentences.append((sent, model))
            
            if len(selected_sentences) >= 4:  # Max 4 sentences for coherence
                break
        
        if not selected_sentences:
            # Fallback: use any valid sentences
            for score, sent, model, pos in scored_sentences[:3]:
                if is_valid_sentence(sent):
                    selected_sentences.append((sent, model))
                    if len(selected_sentences) >= 3:
                        break
        
        if not selected_sentences:
            return ""
        
        # Extract just sentences for ordering
        sentences_only = [s for s, m in selected_sentences]
        embeddings = self._get_embeddings(sentences_only)
        
        if len(embeddings) == 0:
            return ""
        
        # Find best sequence for flow
        if len(sentences_only) > 1:
            # Prioritize AraGPT2 sentences at the start
            aragpt2_indices = [i for i, (_, m) in enumerate(selected_sentences) if m == "aragpt2"]
            start_idx = aragpt2_indices[0] if aragpt2_indices else 0
            sequence = self._find_best_sentence_sequence(sentences_only, embeddings, start_idx)
            ordered_sentences = [sentences_only[i] for i in sequence]
        else:
            ordered_sentences = sentences_only
        
        # Deduplicate
        if len(ordered_sentences) > 1:
            dedup_embeddings = self._get_embeddings(ordered_sentences)
            kept_indices = self._deduplicate_by_embedding(ordered_sentences, dedup_embeddings, threshold=0.88)
            ordered_sentences = [ordered_sentences[i] for i in kept_indices[:4]]
        
        # Add connectors for better flow
        if len(ordered_sentences) >= 2:
            connectors = ["وبالتالي", "إضافة إلى ذلك", "علاوة على ذلك", "كما أن"]
            final_sentences = [ordered_sentences[0]]
            
            for i, sent in enumerate(ordered_sentences[1:], 1):
                # Check if sentence already has a connector
                has_connector = any(c in sent for c in ["و", "ثم", "كما", "لكن", "غير أن", "وبالتالي", "إضافة"])
                
                if not has_connector and i < len(connectors) + 1:
                    connector = connectors[min(i-1, len(connectors)-1)]
                    final_sentences.append(f"{connector}، {sent}")
                else:
                    final_sentences.append(sent)
            
            ordered_sentences = final_sentences
        
        # Join and clean
        result = ' '.join(ordered_sentences)
        
        # Ensure proper punctuation
        result = re.sub(r'\s+', ' ', result)
        if result and not result.endswith(('.', '!', '؟', '?')):
            result += '.'
        
        return result
    
    def merge_outputs(self, model_outputs: Dict[str, str], keywords: List[str] = None) -> str:
        """Merge outputs from all three models intelligently.
        
        Args:
            model_outputs: Dictionary with keys 'aragpt2', 'gpt2', 'mt5'
        
        Returns:
            Merged Arabic paragraph
        """
        # Prioritize AraGPT2 output - if it's good, use it as base
        aragpt2_output = model_outputs.get("aragpt2", "").strip()
        
        # If AraGPT2 has good output, use it primarily with enhancements from others
        if aragpt2_output and len(aragpt2_output.split()) >= 15:
            aragpt2_sentences = self._split_into_sentences(aragpt2_output)
            if len(aragpt2_sentences) >= 2:
                # Use AraGPT2 as primary, supplement with best from others
                all_outputs = {}
                all_outputs["aragpt2"] = aragpt2_output
                
                # Only add other models if they have meaningful content
                for model_name in ["gpt2", "mt5"]:
                    other_output = model_outputs.get(model_name, "").strip()
                    if other_output and len(other_output.split()) >= 10:
                        all_outputs[model_name] = other_output
                
                # If we have multiple sources, merge them
                if len(all_outputs) > 1:
                    return self._merge_multiple_outputs(all_outputs, keywords or [])
                else:
                    # Just use AraGPT2 with better formatting
                    return self._format_single_output(aragpt2_output)
        
        # Otherwise, merge all outputs normally
        return self._merge_multiple_outputs(model_outputs, keywords or [])
    
    def _merge_multiple_outputs(self, model_outputs: Dict[str, str], keywords: List[str]) -> str:
        """Helper to merge multiple model outputs."""
        all_sentences = []
        sentence_weights = []
        
        for model_name, text in model_outputs.items():
            if not text or not text.strip():
                continue
            
            sentences = self._split_into_sentences(text)
            weight = self.weights.get(model_name, 0.1)
            
            for idx, sentence in enumerate(sentences):
                all_sentences.append((sentence, model_name, idx))
                sentence_weights.append(weight)
        
        if not all_sentences:
            return ""
        
        # Create candidates: (sentence, weight, model_name, pos)
        candidates = []
        for (sent, model_name, pos), w in zip(all_sentences, sentence_weights):
            candidates.append((sent, w, model_name, pos))
        
        # Merge intelligently
        merged_text = self._merge_sentences_intelligently(candidates, keywords)
        return merged_text
    
    def _format_single_output(self, text: str) -> str:
        """Format a single model output for better coherence."""
        sentences = self._split_into_sentences(text)
        if len(sentences) <= 1:
            return text
        
        # Reorder sentences for better flow if we have embeddings
        if len(sentences) > 1:
            embeddings = self._get_embeddings(sentences)
            if len(embeddings) > 0:
                sequence = self._find_best_sentence_sequence(sentences, embeddings)
                sentences = [sentences[i] for i in sequence]
        
        result = ' '.join(sentences[:4])  # Max 4 sentences
        result = re.sub(r'\s+', ' ', result)
        if result and not result.endswith(('.', '!', '؟', '?')):
            result += '.'
        return result


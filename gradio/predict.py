import os
import sys
import time
import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

class NERPredictor:
    def __init__(self, model_dir=None):
        """
        Initializes the Named Entity Recognition predictor by loading the
        fine-tuned DistilBERT model and tokenizer from the local directory.
        Resolves model directory path dynamically.
        """
        # Resolve the model directory dynamically relative to this file
        if model_dir is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            # Candidate 1: if predict.py is in workspace/gradio/ and model is in workspace/models/distilbert
            candidate_1 = os.path.abspath(os.path.join(base_dir, "..", "models", "distilbert"))
            # Candidate 2: if predict.py is in workspace/ and model is in workspace/models/distilbert
            candidate_2 = os.path.abspath(os.path.join(base_dir, "models", "distilbert"))
            
            if os.path.exists(candidate_1):
                self.model_dir = candidate_1
            elif os.path.exists(candidate_2):
                self.model_dir = candidate_2
            else:
                self.model_dir = os.path.abspath(os.path.join(base_dir, "models", "distilbert"))
        else:
            self.model_dir = model_dir
            
        self.device = 0 if torch.cuda.is_available() else -1
        
        if not os.path.exists(self.model_dir):
            raise FileNotFoundError(
                f"Model directory not found at '{self.model_dir}'. "
                "Please verify that the fine-tuned model files exist there."
            )
            
        print(f"Loading local DistilBERT NER model from: {self.model_dir} on device: {self.device}")
        
        # Load the custom tokenizer and model from local directory
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_dir, local_files_only=True)
        self.model = AutoModelForTokenClassification.from_pretrained(self.model_dir, local_files_only=True)
        
        # Initialize pipeline with 'simple' aggregation strategy to merge subwords (WordPiece alignment)
        # and consecutive matching tags (e.g. B-PER and I-PER -> PER)
        self.nlp = pipeline(
            "token-classification",
            model=self.model,
            tokenizer=self.tokenizer,
            device=self.device,
            aggregation_strategy="simple"
        )
        print("Model loaded successfully.")

        # Human-readable labels matching the CoNLL-2003 schema
        self.label_mapping = {
            "PER": "Person",
            "ORG": "Organization",
            "LOC": "Location",
            "MISC": "Miscellaneous"
        }

    def predict(self, text: str):
        """
        Runs NER inference on the input text.
        
        Args:
            text (str): Input text containing paragraphs.
            
        Returns:
            tuple: (highlighted_results, entity_table, inference_time_ms)
                - highlighted_results (list of tuples): [(word, label), ...]
                - entity_table (list of dicts): [{'Entity': word, 'Type': label, 'Confidence': score}]
                - inference_time_ms (float): Inference execution time in milliseconds.
        """
        if not text or not text.strip():
            return [], [], 0.0

        # Start timer for real-time inference monitoring
        start_time = time.perf_counter()
        
        # Run prediction
        raw_entities = self.nlp(text)
        
        # Calculate inference time in milliseconds
        inference_time_ms = (time.perf_counter() - start_time) * 1000

        # Sort entities by character start position
        raw_entities = sorted(raw_entities, key=lambda x: x['start'])

        highlighted_results = []
        entity_table = []
        last_idx = 0

        for ent in raw_entities:
            start = ent['start']
            end = ent['end']
            raw_label = ent['entity_group']
            score = float(ent['score'])
            
            # Map tag to user-friendly class name (e.g. PER -> Person)
            label = self.label_mapping.get(raw_label, raw_label)
            word = text[start:end]

            # Add preceding unclassified text segment
            if start > last_idx:
                highlighted_results.append((text[last_idx:start], None))

            # Add the classified entity segment
            highlighted_results.append((word, label))

            # Add a row to the tabular results view
            entity_table.append({
                "Detected Entity": word,
                "Entity Type": label,
                "Confidence Score": f"{score:.2%}"
            })

            last_idx = end

        # Add remaining text segment
        if last_idx < len(text):
            highlighted_results.append((text[last_idx:], None))

        return highlighted_results, entity_table, inference_time_ms

if __name__ == "__main__":
    # Self-test code
    try:
        predictor = NERPredictor()
        test_text = "Alice went to Paris to work at Google."
        hl, tbl, t = predictor.predict(test_text)
        print("Test Highlighted Results:", hl)
        print("Test Tabular Results:", tbl)
        print("Test Inference Time (ms):", t)
    except Exception as e:
        print("Error testing predictor:", e)

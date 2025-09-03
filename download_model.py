from sentence_transformers import SentenceTransformer
from huggingface_hub import snapshot_download
import shutil
import os

# Nom du modèle Hugging Face
model_name = "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"

# Dossier de destination personnalisé
destination_path = "C:/Users/elise/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"

# Téléchargement dans le cache local Hugging Face
cache_path = snapshot_download(repo_id=model_name)

# Copie vers le dossier défini pour LangChain
if not os.path.exists(destination_path):
    os.makedirs(destination_path)

shutil.copytree(cache_path, destination_path, dirs_exist_ok=True)

print(f"Modèle téléchargé et copié dans : {destination_path}")
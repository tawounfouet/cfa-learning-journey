import json
import os

log_path = "/Users/awf/.gemini/antigravity-ide/brain/eaa91f78-08bc-4fd3-a637-080df660eedd/.system_generated/logs/transcript.jsonl"
output_path = "/Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/docs/analyses/session_transcript.md"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(log_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

md_content = []
md_content.append("# Historique complet des Transcripts de la Session\n")
md_content.append("Ce document contient l'historique complet et chronologique de la session de pair-programming.\n")
md_content.append("---\n")

for line in lines:
    if not line.strip():
        continue
    try:
        step = json.loads(line)
    except Exception:
        continue
        
    step_index = step.get("step_index", "?")
    source = step.get("source", "")
    step_type = step.get("type", "")
    content = step.get("content", "")
    created_at = step.get("created_at", "")
    
    md_content.append(f"## Étape {step_index} [{source} - {step_type}] ({created_at})\n")
    
    if content:
        md_content.append("### Contenu :\n")
        # Wrap content in code blocks to preserve formatting (especially logs/code)
        # Check if content has triple backticks, and escape them if so
        escaped_content = content.replace("```", "'' '")
        md_content.append("```text\n" + escaped_content.strip() + "\n```\n")
        
    tool_calls = step.get("tool_calls", [])
    if tool_calls:
        md_content.append("### Appels d'outils :\n")
        for tc in tool_calls:
            name = tc.get("name", "")
            args = tc.get("args", {})
            md_content.append(f"- **Outil** : `{name}`\n")
            
            # Format arguments as json
            args_str = json.dumps(args, indent=2, ensure_ascii=False)
            escaped_args = args_str.replace("```", "'' '")
            md_content.append("  **Arguments** :\n  ```json\n" + escaped_args + "\n  ```\n")
            
    md_content.append("\n---\n")

with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_content))

print("Transcript successfully saved.")

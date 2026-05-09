import pandas as pd
import json
import os

def export_logs_to_csv(user_id):
    log_dir = os.path.join("data", "logs", user_id)
    csv_path = os.path.join("data", f"user_{user_id}_analysis.csv")
    all_data = []
    
    if not os.path.exists(log_dir):
        return csv_path
        
    for filename in os.listdir(log_dir):
        if filename.endswith(".json"):
            with open(os.path.join(log_dir, filename), "r", encoding='utf-8') as f:
                try:
                    logs = json.load(f)
                    
                    if isinstance(logs, dict):
                        logs = [logs]
                        
                    for entry in logs:
                        if isinstance(entry, dict) and 'metrics' in entry:
                            domain = filename.replace("_log.json", "")
                            entry['metrics']['domain'] = domain
                            entry['metrics']['timestamp'] = entry.get('timestamp', '')
                            all_data.append(entry['metrics'])
                except json.JSONDecodeError:
                    pass
    
    if all_data:
        df = pd.DataFrame(all_data)
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        
    return csv_path
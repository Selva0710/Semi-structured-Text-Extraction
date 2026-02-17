import os
import json

def evaluate(pred_folder, gt_folder):
    total_fields = 0
    correct_fields = 0

    for file in os.listdir(gt_folder):
        gt_path = os.path.join(gt_folder, file)
        pred_path = os.path.join(pred_folder, file)
        
        if not os.path.exists(pred_path):
            print(f"Warning: Prediction file {pred_path} not found.")
            continue

        gt = json.load(open(gt_path))
        pred = json.load(open(pred_path))

        for key in gt:
            total_fields += 1
            if str(gt[key]) == str(pred.get(key)):
                correct_fields += 1
            else:
                print(f"Mismatch in {file} for field {key}: GT='{gt[key]}' vs Pred='{pred.get(key)}'")

    if total_fields > 0:
        accuracy = correct_fields / total_fields * 100
        print(f"Field-Level Accuracy: {accuracy:.2f}%")
    else:
        print("No fields to evaluate.")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    evaluate(
        os.path.join(base_dir, "output"), 
        os.path.join(base_dir, "dataset", "ground_truth")
    )

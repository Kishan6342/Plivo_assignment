import json

# Load evaluation metrics
with open("out/eval_metrics.json") as f:
    eval_metrics = json.load(f)

# Load latency metrics
with open("out/latency.json") as f:
    latency = json.load(f)

# Create the final results text
text = []
text.append("FINAL MODEL RESULTS\n")
text.append("=====================================\n")

text.append("\n🔹 OVERALL RESULTS")
text.append(f"\nMacro F1: {eval_metrics.get('macro_f1'):.4f}")

text.append("\n\n🔹 PII METRICS")
text.append(f"\nPII Precision: {eval_metrics.get('pii_precision'):.4f}")
text.append(f"\nPII Recall: {eval_metrics.get('pii_recall'):.4f}")
text.append(f"\nPII F1: {eval_metrics.get('pii_f1'):.4f}")

text.append("\n\n🔹 PER-ENTITY METRICS")
for ent, stats in eval_metrics["per_entity"].items():
    text.append(f"\n{ent}: P={stats['precision']:.4f}, R={stats['recall']:.4f}, F1={stats['f1']:.4f}")

text.append("\n\n🔹 LATENCY")
text.append(f"\np50 latency: {latency['p50_ms']:.2f} ms")
text.append(f"\np95 latency: {latency['p95_ms']:.2f} ms")

# Save final results
with open("final_results.txt", "w") as f:
    f.write("\n".join(text))

print("Saved final_results.txt")


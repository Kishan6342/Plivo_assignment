PII NER Assignment Plivo

Project Overview

This project implements a token level Named Entity Recognition model to detect Personally Identifiable Information in noisy speech to text transcripts
The system predicts character level spans for the following entity types

PII entities PII true
CREDIT_CARD
PHONE
EMAIL
PERSON_NAME
DATE

Non PII entities PII false
CITY
LOCATION

Goals of the Assignment

Build a BERT style token classification model
Generate a synthetic speech to text style noisy dataset
Predict character level entity spans
Achieve high PII precision
Optimize CPU latency with batch size equal to 1
Report the following metrics
Per entity F1
Macro F1
PII precision and recall
p50 and p95 latency

Project Structure

pii_assignment

data
train jsonl
dev jsonl
test jsonl

out
dev_pred json
eval_metrics json
latency json
model safetensors
tokenizer json
config json

scripts
generate_data py
save_final_results py

src
train py
predict py
eval_span_f1 py
measure_latency py
dataset py
labels py
model py

README md

Synthetic Dataset Generation

The synthetic dataset is generated with the following command

python scripts/generate_data.py

The script creates

500 training examples
100 development examples
20 test examples

The data simulates speech to text style noise including

spoken number sequences
dates in spoken format
cities and locations
emails phone numbers credit card numbers
person names

Model Training

Primary model
distilbert base uncased

Optimized low latency model
prajjwal1 bert mini

Example training command

python src/train.py
--model_name distilbert-base-uncased
--train data/train.jsonl
--dev data/dev.jsonl
--epochs 3
--batch_size 16
--lr 5e-5
--out_dir out

The synthetic dataset is clean enough that the model reaches very high F1 scores

Prediction

Run prediction with

python src/predict.py
--model_dir out
--input data/dev.jsonl
--output out/dev_pred.json

Predictions are saved to

out/dev_pred.json

Evaluation

Run span level evaluation with

python src/eval_span_f1.py --gold data/dev.jsonl --pred out/dev_pred.json

Metrics are saved to

out/eval_metrics.json

Final Evaluation Metrics

Macro F1
1.00

PII precision
1.00

PII recall
1.00

PII F1
1.00

Non PII precision
1.00

Non PII recall
1.00

Non PII F1
1.00

The requirement PII precision greater than or equal to 0.80 is satisfied

Latency Evaluation CPU

Latency is measured with

python src/measure_latency.py --model_dir out_mini --runs 50

Latency results for prajjwal1 bert mini

p50 2.21 ms
p95 3.39 ms

The requirement p95 less than or equal to 20 ms is met
The original distilbert model slightly exceeded 20 ms so the optimized mini model is used for final submission

Final Output Files Required for Submission

out/dev_pred.json
predicted spans and entity labels

out/eval_metrics.json
span level evaluation metrics

out/latency.json
p50 and p95 latency values

Model artifacts
saved inside out out_short and out_mini directories

Everything needed for submission is contained in the out directory

Running the Complete Workflow

Step 1 install dependencies

pip install -r requirements.txt

Step 2 generate dataset

python scripts/generate_data.py

Step 3 train model

python src/train.py with the desired arguments

Step 4 run prediction

python src/predict.py with the desired arguments

Step 5 evaluate span F1

python src/eval_span_f1.py with gold and pred paths

Step 6 measure latency

python src/measure_latency.py with model_dir and runs

Conclusion

This project satisfies all requirements of the PII NER assignment

PII detection with character spans
Synthetic data that reflects speech to text noise
High PII precision and F1
p95 latency under 20 ms on CPU
Clean outputs organized in the repository and ready for submission

If needed a submission text file and a zip archive can be prepared using the outputs in the out directory

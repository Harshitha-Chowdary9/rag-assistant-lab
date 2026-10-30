# My GitHub projects (practice knowledge base)

This document is the sample knowledge base for the RAG assistant. The best
test questions are ones where YOU know the right answer - then you can see
immediately whether retrieval and generation worked. Replace or extend this
file with anything you like (notes, a PDF, documentation).

## message-risk-lab
A text risk-scoring service for spam and scam messages. It embeds messages
with the sentence-transformers model all-MiniLM-L6-v2 (384-dimensional
vectors) and classifies them with a balanced logistic regression trained on
the public UCI SMS Spam Collection. Evaluation used bootstrap 95% confidence
intervals; test PR-AUC is 0.976. A FastAPI service returns the score plus
the three most similar known-spam messages as an explanation, and a /metrics
endpoint tracks requests. It has 9 tests and GitHub Actions CI.

## ab-engagement-lab
A product analytics project on the UCI Online Shoppers dataset (12,330 real
e-commerce sessions). It contains a SQL + Python pipeline (staging table,
typed sessions table, monthly metrics), a simulated A/B test analysis with
a two-proportion z-test, bootstrap confidence intervals, power and sample
size planning, and a conversion predictor (logistic regression, PR-AUC 0.655).

## simulation-job-runner
A simulation job queue with a FastAPI API and a worker that processes jobs
stored in PostgreSQL. Tests run against a real ephemeral PostgreSQL started
by the pgserver package, so no Docker is needed. It has GitHub Actions CI
running pytest on every push.

## payment-event-lab
A payments-style event processing project: events are validated, stored,
and reconciled, with tests covering the processing rules.

## telemetry-lens
A service telemetry exploration project with dashboards and GitHub Actions
CI that runs on every push.

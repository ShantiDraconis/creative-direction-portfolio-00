# Operational specification

Define baseline B as a versioned immutable snapshot of assets, exposure, costs and constraints. A decision D references B and a directed acyclic graph of evidence dependencies. Outcomes O are collected after intervention and must not be used as inputs to the original decision.

A1-inspired normalization: rate = incidents / exposure × 1000, for positive exposure only. A2-inspired non-circularity: reject cyclic evidence dependencies. A3-inspired totality: zero or missing exposure yields unavailable, never zero risk. A4-inspired comparability: pooled rates are exposure-weighted; duplicating identical observations preserves the rate, but different duty cycles require stratification. These are new operational definitions, not the original PDE axioms.

Decision admissibility requires complete mandatory evidence, acyclic dependencies, nonnegative costs, approved budget, safety authorization and human approval. Missing evidence fails closed. Safety authorization is external and cannot be inferred from numerical scores.

Proposition: for n>0 and E>0, (nF)/(nE)=F/E. This elementary algebraic identity supports replication invariance, not general comparability. No Lean proof has been executed.

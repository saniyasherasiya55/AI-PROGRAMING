# Program 11: Simple Expert System for Medical Diagnosis
# (For learning only - not real medical advice)

# Knowledge base: disease -> list of symptoms
knowledge = {
    "Common Cold": ["sneezing", "runny nose", "sore throat", "cough"],
    "Flu": ["fever", "body pain", "headache", "cough", "tiredness"],
    "Malaria": ["fever", "chills", "sweating", "headache"],
    "Food Poisoning": ["vomiting", "stomach pain", "diarrhea", "fever"],
}

# collect all unique symptoms
all_symptoms = []
for symptoms in knowledge.values():
    for s in symptoms:
        if s not in all_symptoms:
            all_symptoms.append(s)

print("Medical Expert System")
print("Answer yes or no.\n")

patient = []
for s in all_symptoms:
    ans = input(f"Do you have {s}? ").strip().lower()
    if ans == "yes":
        patient.append(s)

# inference: find the disease with the most matching symptoms
best_disease = None
best_score = 0
for disease, symptoms in knowledge.items():
    score = len([s for s in symptoms if s in patient])
    if score > best_score:
        best_score = score
        best_disease = disease

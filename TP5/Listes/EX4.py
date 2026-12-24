patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
fusion = patient_A + patient_B
print(fusion)
print(sum(fusion) / len(fusion))
print(max(fusion))
print(min(fusion))
for m in fusion:
    if m > 37.5:
        print(m)
fusion_tries = sorted(fusion)
print(fusion_tries)
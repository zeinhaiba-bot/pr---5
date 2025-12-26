weight, height = map(float, input("Ваш вес(кг) и рост(м)").split())
imt = weight/(height*height)
print(f"индекс массы тела:{round(imt,1)}")
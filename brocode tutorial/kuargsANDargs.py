def print_address(*args, **kwargs):
    
    for arg in args:
        print(arg, end=" ")
    print()

    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_address("Dr.", "Spongebob", "Squarepants", "III",
              street="123 Fake St.",
              city="Detroit",
              state="MI",
              zip="54321")



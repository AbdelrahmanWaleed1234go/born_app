from streamlit import *

write("Welcome in my app")



age = number_input("Enter your age:")

year_now = number_input("Enter year now:")

if age:
    born_year = year_now - age
    write(f"you born in {born_year}")

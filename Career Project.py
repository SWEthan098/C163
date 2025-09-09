# This is a compound interest calculator project!!

principal = int(input("Initial Investment:"))
rate = 0.02
years = int(input("How many years do you plan to hold this investment?:"))
compounds_per_year = 12
print("Starting Amount: $", principal)
print("Annual Rate:", rate * 100, "%")
print("Years:", years)
print("Compounds per year:", compounds_per_year)
# Based off the info I've put in this will be based off the interest formula FV = P * (1+ r/n)^n*t
p_rate = rate / compounds_per_year
print(p_rate)
total_periods = compounds_per_year * years
print(total_periods)
growth_factor = (1+ p_rate) ** total_periods
print(growth_factor)
#Possibly clean up around here so the extra numbers don't Print
f_value = principal * growth_factor
print(f"Future Value: ${f_value:.2f}")
#The Fstring was taught this way in zybooks to round to only 2 digits after the decimal
answer = input("Would you like to see the yearly progression? (yes/no):")
print("You typed:", answer)
#Simple yes or no question
if answer.lower() == "yes":
    print("Here is the progression:")
    for year in range(1, years + 1):
        #range function basically is counting through the sequence so 1, 2, 3 and the + 1 is because it essentially starts at 0 but doesn't print it
        amount = principal * (1+ rate / compounds_per_year) ** (compounds_per_year * year)
        print(f"Year {year}: ${amount:.2f}")
else:
    print("Have a nice day!")
    #Current code only works with whole numbers gotta switch around floats :(


    
SWEthan098 
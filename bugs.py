# Software Bug Tracking System 

# Requirements 

# Ask the user to enter the project name, bug ID, and bug description . 

name=input("Enter the project name")
bug_Id=input("Enter the bug ID")
bug_desc=input("Enter the description of the project")



# Ask for the bug severity score (1–5). 
severity=int(input("Enter the severity score of bug from 1-5"))


#Ask for the estimated hours required to fix the bug. 
estimated_hours=float(input("Estimated hours required to fixed the bug"))


#Ask for the developer's hourly rate. 
hourly_rate=float(input("Enter the developer's hourly rate"))

# Ask whether the bug is reproducible (yes or no). 
is_reproducible=input("enter if the bug is reproducible or not(in yes or no)")


# Calculate the estimated fixing cost. 
estimated_fixing_cost=estimated_hours*hourly_rate

# Calculate testing time as 25% of the fixing hours.
testing_time=0.25*estimated_fixing_cost 

# Calculate the total estimated development time and cost, including testing. 
# Calculate total development time
total_development_time = estimated_hours + testing_time

total_estimated_cost=total_development_time * hourly_rate # Calculate total estimated cost including testing
# total_cost = total_development_time * hourly_rate


# Use comparison operators to determine whether: 

# The bug is critical (severity ≥ 4). '
is_critical = severity >= 4
requires_more_hours = estimated_hours > 8
exceeds_budget = total_estimated_cost > 1000
urgent_attention = is_critical and is_reproducible == "yes"


if severity>=4:
    print("Bug fixing requires more than 8 hours")


    print("total estimated cost exceeds $1000")
    print("The bug requires urgent attention (critical and reproducible)")
else:
    print("Bug severity is low")

# Fixing the bug requires more than 8 hours. 


# Total estimated cost exceeds $1,000. 

# The bug requires urgent attention (critical and reproducible). 

# Display a formatted bug report using f-strings.'

print(f"Critical Bug: {is_critical}")
print(f"Requires More Than 8 Hours: {requires_more_hours}")
print(f"Cost Exceeds $1000: {exceeds_budget}")
print(f"Requires Urgent Attention: {urgent_attention}")
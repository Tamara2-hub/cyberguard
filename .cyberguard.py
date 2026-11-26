
print("========================================\nCYBERGUARD v1.0\nPERSONAL SECURITY MONITORING SYSTEM========================================")


print("\nWelcome, Security Analyst!")
print("Your mission is to monitor account information")
print("and identify potential threats.")
print("\nStarting security assessment...\n")

user = input("Enter Username: ")
email = input("Enter Email Address: ")
pas = input("Enter Password: ")
age = int(input("Enter Age: "))
ip = input("Enter IP Address: ")
fail = int(input("Enter Failed Login Attempts: "))


acc = input("Enter Account Status (Active/Inactive): ").lower()
if acc == "active":
    accStatus = True
else:
    accStatus = False
    
if fail == 0:
    loginAlert = "No failed login attempts detected"
elif fail >= 1 and fail <= 4:
    loginAlert = "Low security alert"
else:
    loginAlert = "Critical warning: Possible brute-force attack"



if accStatus == False:
    accountAlert = "Account access is currently disabled"

else:
    accountAlert = "Account is currently active"

if accStatus == True and fail < 5:
    criticalAlert = "No critical login threat detected"
elif accStatus == True and fail >= 5:
    criticalAlert = "Possible brute-force attack detected"
else:
    criticalAlert = "Account is inactive"

passwordLength = len(pas)
if passwordLength < 8:
    ass = "WEAK Password"
elif passwordLength <= 11:
    ass = "MODERATE Password"
else:
    ass = "STRONG Password"



if accStatus == False:
    threatLevel = "INACTIVE"
    recommendation = "Verify why the account is disabled before restoring access."
elif fail >= 5:
    threatLevel = "HIGH"
    recommendation = "Investigate the login activity and secure the account immediately."
elif fail >= 1:
    threatLevel = "LOW"
    recommendation = "Monitor the account for further suspicious login attempts."
else:
    threatLevel = "LOW"
    recommendation = "No immediate action required. Continue monitoring the account."
    
print("==================CYBERGUARD SECURITY REPORT=====================================")

print("USER INFORMATION")
print("----------------------------------------")
print(f"Username: {user}")
print(f"Email: {email}")
print(f"Age: {age}")
print(f"IP Address: {ip}")

if accStatus == True:
    print("Account Status: ACTIVE")
else:
    print("Account Status: INACTIVE")


print("\nSECURITY ANALYSIS----------------------------------------")
print(f"Password Assessment: {ass}")
print(f"Failed Login Attempts: {fail}")


print("THREAT DETECTION\n----------------------------------------")
print(loginAlert)
print(accountAlert)
print(criticalAlert)


print("\nFINAL SECURITY STATUS")
print("----------------------------------------")
print(f"THREAT LEVEL: {threatLevel}")

print("\nRECOMMENDATION:")
print(recommendation)

print("\n===============================END OF SECURITY REPORT========================================")
# 1) Ask the student if they had a medical cause and store the answer in `medical_cause`.
#    (Also clean the input so it becomes either 'Y' or 'N'.)
medical_cause=input("did you have a medical cause(Y/N) ").strip().upper()
# 2) If `medical_cause` is 'Y':
#    - Print that the student is allowed to attend the exam.
if medical_cause== 'Y':
    print("you are allowed")
else:
    atten=int(input("enter the students attendance"))
    if atten >= 75:
        print("allowed")
    else:
        print("not allowed")
# 3) Otherwise (medical_cause is 'N'):
#    a) Ask for the student’s attendance percentage and store it in `atten`.
#    b) If `atten` is 75 or more:
#       - Print "Allowed"
#    c) Else:
#       - Print "Not allowed"
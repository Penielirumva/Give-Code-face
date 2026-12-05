# Read the three course marks as whole numbers for program simplicity.
computingmark = int(input("Enter the Intro to Computing mark: "))
precalculusmark = int(input("Enter the WOC Precalculus I mark: "))
fdemark = int(input("Enter the FDE I mark: "))

# Only marks from 0 to 100 are accepted.
if (0 <= computingmark <= 100 and 0 <= precalculusmark <= 100 and 0 <= fdemark <= 100):
  
    # Lets Check the highest grade first because a mark can meet several cutoffs.

    # Intro to Computing
    if computingmark >= 85:
        computingGrade = "A+"
    elif computingmark >= 80:
        computingGrade = "A"
    elif computingmark >= 75:
        computingGrade = "B+"
    elif computingmark >= 70:
        computingGrade = "B"
    elif computingmark >= 65:
        computingGrade = "C+"
    elif computingmark >= 60:
        computingGrade = "C"
    elif computingmark >= 55:
        computingGrade = "D+"
    elif computingmark >= 50:
        computingGrade = "D"
    else:
        computingGrade = "E"
# precalculus
    if precalculusmark >= 85:
        precalculusGrade = "A+"
    elif precalculusmark >= 80:
        precalculusGrade = "A"
    elif precalculusmark >= 75:
        precalculusGrade = "B+"
    elif precalculusmark >= 70:
        precalculusGrade = "B"
    elif precalculusmark >= 65:
        precalculusGrade = "C+"
    elif precalculusmark >= 60:
        precalculusGrade = "C"
    elif precalculusmark >= 55:
        precalculusGrade = "D+"
    elif precalculusmark >= 50:
        precalculusGrade = "D"
    else:
        precalculusGrade = "E"

        # fde

    if fdemark >= 85:
        fdeGrade = "A+"
    elif fdemark >= 80:
        fdeGrade = "A"
    elif fdemark >= 75:
        fdeGrade = "B+"
    elif fdemark >= 70:
        fdeGrade = "B"
    elif fdemark >= 65:
        fdeGrade = "C+"
    elif fdemark >= 60:
        fdeGrade = "C"
    elif fdemark >= 55:
        fdeGrade = "D+"
    elif fdemark >= 50:
        fdeGrade = "D"
    else:
        fdeGrade = "E"

    # Decide separately whether each course meets the D+ pass mark.
    pass_mark = 55

    if computingmark >= pass_mark:
        computing_result = "Pass"
    else:
        computing_result = "Fail"

    if precalculusmark >= pass_mark:
        precalculus_result = "Pass"
    else:
        precalculus_result = "Fail"

    if fdemark >= pass_mark:
        fde_result = "Pass"
    else:
        fde_result = "Fail"

    # Calculate the average and check the overall pass rule.
    average_mark = (computingmark + precalculusmark + fdemark) / 3

    if (average_mark >= pass_mark and computing_result == "Pass" and precalculus_result == "Pass"
     and fde_result == "Pass"):
        overall_verdict = "Pass"
    else:
        overall_verdict = "Fail"

    # Display each course result, then the average and verdict.
    print("\nGrade Checker Results")
    print(f"Intro to Computing: {computingGrade} ({computing_result})")
    print(f"WOC Precalculus I: {precalculusGrade} ({precalculus_result})")
    print(f"FDE I: {fdeGrade} ({fde_result})")
    print(f"\nAverage: {int(average_mark)}%")
    print(f"Overall verdict: {overall_verdict}")
else:
    if computingmark < 0 or computingmark > 100:
        print("Invalid mark for Intro to Computing. Enter a mark from 0 to 100.")

    if precalculusmark < 0 or precalculusmark > 100:
        print("Invalid mark for WOC Precalculus I. Enter a mark from 0 to 100.")

    if fdemark < 0 or fdemark > 100:
        print("Invalid mark for FDE I. Enter a mark from 0 to 100.")
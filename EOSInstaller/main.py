
import pandas as pd

# Welcome text
print("Welcome to the Package Manager!")

# Read csv
packageFile = pd.read_csv("packages.csv")

# Main loop
while True:

    choice = input(
        "\n[C]heck packages\n"
        "[I]nstall packages\n"
        "[U]ninstall packages\n"
        "[F]ull package details\n"
        "[Q]uit\n"
        "Choice: "
    ).upper()

    # Check installed packages
    if choice == "C":

        yes_installed = packageFile.loc[
            packageFile["Installed"] == True, "Package"
        ].tolist()

        no_installed = packageFile.loc[
            packageFile["Installed"] == False, "Package"
        ].tolist()

        for package in yes_installed:
            print(f"{package} is installed")

        for package in no_installed:
            print(f"{package} is not installed")


    # Install packages
    elif choice == "I":

        for index, row in packageFile.iterrows():

            package = row["Package"]

            # Check if package is already installed
            if row["Installed"] == True:
                print(f"{package} is already installed")
                continue

            # Ask whether the user wants to install
            install_choice = input(
                f"\nWould you like to install {package}? (Y/N): "
            ).upper()

            if install_choice == "Y":

                print(f"\nInstallation command: {row['Command']}")

                # Confirm installation
                confirm = input(
                    f"Did {package} install successfully? (Y/N): "
                ).upper()

                if confirm == "Y":

                    packageFile.at[index, "Installed"] = True
                    packageFile.to_csv("packages.csv", index=False)

                    print(f"{package} marked as installed.")

                else:
                    print(f"{package} was not marked as installed.")

            elif install_choice == "N":
                print(f"Skipping {package}")

            else:
                print("Invalid choice. Skipping package.")


    # Uninstall packages
    elif choice == "U":

        package_name = input(
            "\nEnter the name of the package to uninstall: "
        ).strip()

        # Find matching package
        matching_package = packageFile[
            packageFile["Package"].str.lower() == package_name.lower()
        ]

        if matching_package.empty:
            print(f"{package_name} was not found in the package list.")

        else:
            index = matching_package.index[0]

            # Check if package is installed
            if packageFile.at[index, "Installed"] == True:

                confirm = input(
                    f"Are you sure you want to mark {package_name} as uninstalled? (Y/N): "
                ).upper()

                if confirm == "Y":

                    packageFile.at[index, "Installed"] = False
                    packageFile.to_csv("packages.csv", index=False)

                    print(f"{package_name} marked as uninstalled.")

                elif confirm == "N":
                    print(f"Skipping {package_name}")

                else:
                    print("Invalid choice.")

            else:
                print(f"{package_name} is already uninstalled.")


    # Display full package details
    elif choice == "F":

        print("\n--- Package Details ---")

        print(packageFile.to_string(index=False))


    # Quit program
    elif choice == "Q":

        print("Exiting program.")
        break


    # Invalid menu choice
    else:
        print("Invalid choice. Try again.")


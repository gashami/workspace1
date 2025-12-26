import os
import xml.etree.ElementTree as ET

# Constant directory containing subdirectories with test_result.xml files
constant_directory = '/home/demissew/Desktop/Latest/11603865'  #'/Users/petericci/Desktop/Latest/11568171/' 

#Reporting constants
build =  'UMS1.240320.001'  #'UMS1.240312.002'  #SMS1.240112.003
testdate ='2024-03-20'

# List to store entries
entries = []

# Set to store unique entries
unique_entries = set()

# Dictionary to store summary counts for each module
module_summary = {}

# Iterate over each subdirectory in the constant directory
for subdir in os.listdir(constant_directory):
    subdir_path = os.path.join(constant_directory, subdir)

    # Check if it's a directory
    if os.path.isdir(subdir_path):
        # Look for test_result.xml files within each subdirectory
        for filename in os.listdir(subdir_path):
            if filename == "test_result.xml":
                file_path = os.path.join(subdir_path, filename)

                # Load the XML content
                tree = ET.parse(file_path)
                root = tree.getroot()

                # Iterate over each Module
                for module in root.findall('.//Module'):
                    module_name = module.attrib['name']
                    abi = module.attrib['abi']

                    # Initialize module counts in the summary dictionary
                    if module_name not in module_summary:
                        module_summary[module_name] = {'total': 0, 'pass': 0, 'fail': 0, 'IGNORED': 0, 'ASSUMPTION_FAILURE': 0, 'assumption_failure': 0, 'ignored': 0}

                    # Iterate over each TestCase within the Module
                    for test_case in module.findall('.//TestCase'):
                        test_case_name = test_case.attrib['name']

                        # Iterate over each Test within the TestCase
                        for test in test_case.findall('.//Test'):
                            # Convert the result to lowercase
                            test_result_lower = test.attrib['result'].lower()

                            # Handle special cases for aggregation
                            if test_result_lower == 'ignored':
                                test_result_lower = 'IGNORED'
                            elif test_result_lower == 'assumption_failure':
                                test_result_lower = 'ASSUMPTION_FAILURE'

                            # Increment result count for the module
                            module_summary[module_name][test_result_lower] += 1

                            # Check if the entry is unique
                            entry = f"{testdate},{build},{abi}, {module_name}, {test_case_name}, {test.attrib['name']}, {test_result_lower}"
                            if entry not in unique_entries:
                                # Add to the set and list
                                unique_entries.add(entry)
                                entries.append(entry)

                    # Increment total count for the module (sum of all tests)
                    module_summary[module_name]['total'] += len(module.findall('.//Test'))

# Sort the entries by module and then by testcase
entries.sort(key=lambda x: (x.split(', ')[1], x.split(', ')[2]))

# Open an output file to write the sorted results
with open('output_results_sorted.txt', 'a') as output_file:
    # Write headers to the file
    output_file.write("Test Run, Build, Version, Module, TestCase, Test, Result\n")

    # Write sorted entries to the file
    for entry in entries:
        if not entry.endswith('pass'): 
            output_file.write(entry + '\n')

# Open a summary file to write the aggregated results
with open('summary_results.txt', 'a') as summary_file:
    # Write headers to the file
    summary_file.write("Test Run, Build, ABI, Module, Total Passed, Total Failed, Assumption Failures, Ignored, Total Tests, Results\n")

    # Write module-wise summary to the file
    for module, counts in module_summary.items():
        # Calculate the Results column based on the logic you provided
        results = 'Full Pass' if counts['total'] == counts['pass'] or counts['fail'] == 0 else 'Partial Fail'

        summary_file.write(f"{testdate},{build},{abi}, {module}, {counts['pass']}, {counts['fail']}, {counts['ASSUMPTION_FAILURE']}, {counts['IGNORED']}, {counts['total']}, {results}\n")

print("Sorted results saved to output_results_sorted.txt")
print("Summary results saved to summary_results.txt")

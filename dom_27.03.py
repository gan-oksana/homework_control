from typing import Iterable, Iterator, List


print("Our tasks:\n"
      "1 - generator function yield\n"
      "2 - function that will return a bunch of repetitions\n")


chosen_task = input("Choose task number: ")

if chosen_task == "1":

    def read_log_file(file_path, specifiers):
        specifiers = [f"[{specifiers.upper()}]" for spec in specifiers]
        with open(file_path, 'r') as file:
            capturing = False
        for line in file:
            line = line.strip()
            if any(line.startswith(spec) for spec in specifiers):
                capturing = True
                if capturing:
                    yield line
                if line and any(line.startswith(spec) for spec in specifiers):
                    capturing = len(specifiers) == 1
                elif not line:
                    capturing = False
                if capturing and not line:
                    capturing = False


    file_path = 'path/to/your/logfile.log'
    specifiers = ['INFO', 'WARNING']

    for line in read_log_file(file_path, specifiers):
        print(line)

elif chosen_task == "2":

    def group_repeats(lst):
        if not lst:
            return

        current_value = lst[0]
        current_group = [current_value]

        for value in lst[1:]:
            if value == current_value:
                current_group.append(value)
            else:
                yield current_group
                current_value = value
                current_group = [value]

        yield current_group

    input_list = [1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 4, 5, 4, 4, 7]
    generator = group_repeats(input_list)

    for group in generator:
        if len(set(group)) == 1:
            print(group)

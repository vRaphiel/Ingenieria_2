from fuzzingbook.MutationFuzzer import FunctionCoverageRunner
from fuzzingbook.GreyboxFuzzer import getPathID

def crashme(s: str) -> None:
    if len(s) > 0 and s[0] == 'b':
        if len(s) > 1 and s[1] == 'a':
            if len(s) > 2 and s[2] == 'd':
                if len(s) > 3 and s[3] == '!':
                    raise Exception()

print('\n')
crashme_runner = FunctionCoverageRunner(crashme)
result, outcome = crashme_runner.run("bad!")
locations = crashme_runner.coverage()

print(result)
print(outcome)
print(locations)

for location in locations:
    if location[0] == 'crashme':
        print(location[0], location[1])
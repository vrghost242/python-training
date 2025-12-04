#Lets get a list of all the methods of string, underscore is a trick
list_ =  dir(str)


with_underscore = [meth for meth in list_ if meth.startswith('_[a-Z]') ]
with_double_underscore = [meth for meth in list_ if meth.startswith('__') ]
no_undescore = [ meth for meth in list_ if meth not in with_underscore and meth not in with_double_underscore]

def print_line(opt1, opt2, opt3):
    print(
        f"{opt1:<15} {opt2:<15} {opt3:<15}"
    )

print_line("Private Methods", "Dunder Methods", "Public Methods")
for i in range(max(len(with_underscore), len(with_double_underscore), len(no_undescore))):
    print_line(
        opt1=with_underscore[i] if i < len(with_underscore) else "",
        opt2=with_double_underscore[i] if i < len(with_double_underscore) else "",
        opt3=no_undescore[i] if i < len(no_undescore) else ""
    )
with open("split.xy", "r") as file:
    source = file.read()
def blank(n):
    for i in range(n):
        print()
print("=========== SOURCE CODE ===========")
print()
print(source)
print("=================================")
blank(3)
print("============ OUTPUT ============")
blank(1)
def analyse(source):
    err=['IncompleteSyntax','UnidentifiedSyntax','Error','TooManyCommands']
    w=list(source)
    x='>>  '
    end=w.index('\n')
    last=end-1
    texl=last-2
    tex=w[4:texl]
    if w[0]=='*' and w[1]=='%' and w[last]=='^':
        for e in tex:
            x=x+e
    elif w[0]=='&' and w[1]==' ':
        return None
    elif w[last]==' ':
        x=err[0]
    elif w[0]!='*' or w[1]!='%' or w[last]!='^':
        x=err[1]
    elif len(w)>end:
        x=err[3]
    return x
print(analyse(source))


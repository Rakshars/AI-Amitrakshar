def resolve(c1, c2):
    resolvents = set()
    for literal in c1:
        complement = literal[1:] if literal.startswith('~') else '~' + literal
        if complement in c2:
            new_clause = (c1 - {literal}) | (c2 - {complement})
            resolvents.add(frozenset(new_clause))
    return resolvents
def resolution(kb, query):
    clauses = set(frozenset(c) for c in kb)
    negated_query = '~' + query
    clauses.add(frozenset({negated_query}))
    print("\nInitial Clauses:")
    for c in clauses:
        print(c)
    while True:
        new_clauses = set()
        clause_list = list(clauses)
        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                resolvents = resolve(clause_list[i], clause_list[j])
                if frozenset() in resolvents:
                    print("\nEmpty clause generated!")
                    return True
                new_clauses.update(resolvents)
        if new_clauses.issubset(clauses):
            return False
        clauses.update(new_clauses)
kb = [
    {'~U', '~P', 'A'},
    {'~A', '~O', 'G'},
    {'~G', 'T'},
    {'U'},
    {'P'},
    {'O'}
]
query = 'T'
print("KNOWLEDGE BASE")
print("1. (U AND P) -> A")
print("2. (A AND O) -> G")
print("3. G -> T")
print("4. U")
print("5. P")
print("6. O")
print("\nQuery: Transaction can be performed (T)")
result = resolution(kb, query)
if result:
    print("\nSUCCESS: Query is proved using Resolution.")
    print("A transaction can be performed.")
    print("KB entails T.")
else:
    print("\nQuery cannot be proved.")
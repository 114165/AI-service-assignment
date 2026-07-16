from guardrails import validateDynamicSql


tests = [

    "SELECT * FROM employees",

    "DROP TABLE employees",

    "DELETE FROM employees WHERE id=1",

    "  dRoP   TABLE users "

]


for t in tests:

    print(t)
    print(validateDynamicSql(t))
    print("----------------")
import ply.yacc as yacc
from lex_arithmetique import tokens

def p_expression_num(p):
    """expression : NUMBER"""
    p[0] = p[1]

def p_expression_inv(p):
    """expression : INVERSE"""
    p[0] = -p[1]

operations = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y
}

def p_expression_op(p):
    '''expression : expression ADD_OP expression
                  | expression MUL_OP expression'''
    p[0] = operations[p[2]](p[1], p[3])

def p_error(p):
    print("Syntax error in line {}".format(p.lineno))
    print("Illegal character '%s'" % p.value[0])

precedence = (
    ("left", "ADD_OP"),
    ("left", "MUL_OP"),
)

parser = yacc.yacc(outputdir='generated')

if __name__ == "__main__":
    import sys
    input = open(sys.argv[1]).read()
    result = parser.parse(input, debug = True)
    print(result)

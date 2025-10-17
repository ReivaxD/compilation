import ply.lex as lex

tokens = (
    'NUMBER',
    'INVERSE',
    'ADD_OP',
    'MUL_OP'
)

t_ADD_OP = r'[+-]'
t_MUL_OP = r'[*/]'

def t_INVERSE(t):
    r'\d-(\.\d*)?'
    t.value = -float(t.value)
    return t 

def t_NUMBER(t):
    r'\d+(\.\d*)?'
    t.value = float(t.value)
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

t_ignore = ' |\t'

def t_error (t):
    print("Illegalcharacter '%s'" %t.value[0])
    t.lexer.skip(1)

lexer = lex.lex()

if __name__ == "__main__" :
    import sys
    lexer.input(sys.stdin.read())
    for token in lex.lexer:
        print("line %d : %s (%s) " % (token.lineno, token.type , token.value))

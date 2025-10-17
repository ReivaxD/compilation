import ply.lex as lex

tokens = (
    'NUMBER',
    'ADD_OP',
    'MUL_OP',
    'LPARENT',
    'RPARENT',
)

#r pas en lien avec lex, veut dire que la chaine de char est brut (\n considéré comme caractère)

p_count = 0

t_ADD_OP = r'\+ | \-'
t_MUL_OP = r'\* | \/'

def t_LPARENT(t):
    r'\('
    global p_count
    p_count += 1

def t_RPARENT(t):
    r'\)'
    global p_count
    p_count -= 1

def t_NUMBER(t):
    r'\d+(\.\d+)?'
    try:
        t.value = int(t.value)
    except ValueError:
        t.value = float(t.value)
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

t_ignore = ' \t'

def t_error(t):
    print("Illegal character", t.value[0])
    t.lexer.skip(1)

if __name__ == "__main__":
    import sys
    lexer = lex.lex()
    lexer.input(sys.stdin.read())
    for token in lexer:
        print("line %d : %s (%s) " %(token.lineno,token.type, token.value))
    if(p_count != 0):
        print("erreur parenthese")

    while True:
        tok = lexer.token()
        if not tok:
            break
        print(tok)

import re
import operator

OPS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '^': operator.pow
}

PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}

def infix_to_rpn(expression):
    tokens = re.findall(r'\d+\.?\d*|[+\-*/^()]', expression.replace(' ', ''))
    output = []
    stack = []
    
    for token in tokens:
        if token.replace('.', '').isdigit():
            output.append(token)
        elif token in OPS:
            while (stack and stack[-1] in OPS and 
                   PRECEDENCE[stack[-1]] >= PRECEDENCE[token]):
                output.append(stack.pop())
            stack.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()
    
    while stack:
        output.append(stack.pop())
    
    return output

def evaluate_rpn(rpn):
    stack = []
    for token in rpn:
        if token.replace('.', '').isdigit():
            stack.append(float(token))
        elif token in OPS:
            b, a = stack.pop(), stack.pop()
            stack.append(OPS[token](a, b))
    return stack[0]

def main():
    print("RPN Калькулятор (инфикс → RPN → результат)")
    print("Поддерживает: +, -, *, /, ^, скобки")
    print("Примеры: 2 + 3 * 4, (5 + 3) / 2, 2 ^ 3")
    
    expr = input("\nВведите выражение: ").strip()
    if not expr:
        print("Пустое выражение.")
        return
    
    try:
        rpn = infix_to_rpn(expr)
        result = evaluate_rpn(rpn)
        
        print(f"Инфикс: {expr}")
        print(f"RPN: {' '.join(rpn)}")
        print(f"Результат: {result}")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()

from collections import deque

def stack_push(st, item):
    st.append(item)

def stack_pop(st):
    if not st:
        raise IndexError("Стек пуст")
    return st.pop()

def stack_peek(st):
    if not st:
        return None
    return st[-1]

def stack_is_empty(st):
    return len(st) == 0

def queue_enqueue(q, item):
    q.append(item)

def queue_dequeue(q):
    if not q:
        raise IndexError("Очередь пуста")
    return q.popleft()

def queue_peek(q):
    if not q:
        return None
    return q[0]

def queue_is_empty(q):
    return len(q) == 0

def is_balanced(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    st = []
    for char in s:
        if char in "([{":
            st.append(char)
        elif char in ")]}":
            if not st or st[-1] != pairs[char]:
                return False
            st.pop()    
    return len(st) == 0

if __name__ == "__main__":
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    print("peek:", stack_peek(st))
    print("pop:", stack_pop(st))
    print("is_empty:", stack_is_empty(st))

    q = deque()
    queue_enqueue(q, "a")
    queue_enqueue(q, "b")
    print("peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q))
    print("is_empty:", queue_is_empty(q))

    print("balanced ([{}]):", is_balanced("([{}])"))
    print("balanced ([)]:", is_balanced("([)]"))
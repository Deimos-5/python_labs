class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values):
    head = None
    for val in reversed(values):
        head = Node(val, head)
    return head

def ll_to_list(head):
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result

def ll_length(head):
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count

def ll_prepend(head, value):
    return Node(value, head)

def ll_append(head, value):
    new_node = Node(value)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head

def ll_insert(head, idx, value):
    if idx < 0 or idx > ll_length(head):
        raise IndexError("Индекс вне диапазона")
    if idx == 0:
        return ll_prepend(head, value)
    current = head
    for _ in range(idx - 1):
        current = current.next
    current.next = Node(value, current.next)
    return head

def ll_remove(head, value):
    if head is None:
        return None
    if head.value == value:
        return head.next    
    current = head
    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next
    return head

def ll_reverse(head):
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev

def ll_repr(head):
    if head is None:
        return "None"
    parts = []
    current = head
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    return " -> ".join(parts) + " -> None"

if __name__ == "__main__":
    head = ll_from_list([1, 2, 3, 4, 5])
    print("До reverse:", ll_repr(head))
    head = ll_reverse(head)
    print("После reverse:", ll_repr(head))
    
    head2 = ll_from_list([])
    print("Пустой список:", ll_repr(head2))
    
    head3 = ll_from_list([10])
    print("Один элемент:", ll_repr(head3))
    
    head = ll_prepend(head, 0)
    print("После prepend(0):", ll_repr(head))
    
    head = ll_append(head, 6)
    print("После append(6):", ll_repr(head))
    
    head = ll_insert(head, 3, 99)
    print("После insert(3, 99):", ll_repr(head))
    
    head = ll_remove(head, 99)
    print("После remove(99):", ll_repr(head))
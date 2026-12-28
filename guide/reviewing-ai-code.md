# 4. Reviewing AI code

AI code is usually tidy and confident, which makes its mistakes easy to miss. All eight of these can pass a normal test suite.

### 1. The key is missing something

```python
cache[month] = build_report(account, month)
```

Two accounts now share one report. **Ask:** does everything that changes the answer appear in the key?

### 2. Check, then act

```python
if seat.is_free():
    seat.book(user)
```

Two requests can both see a free seat. **Ask:** what if this runs twice at the same time?

### 3. The error disappears

```python
try:
    save(order)
except Exception:
    return []
```

The failure now looks like an empty result. **Ask:** who finds out when this breaks?

### 4. Text compared as if it were time

```python
if event["at"] > latest["at"]:
```

`08:30-05:00` is later than `12:00+00:00`, but it sorts first as text. **Ask:** are these really the same kind of value?

### 5. One query per row

```python
for order in orders:
    order.customer = db.get_customer(order.customer_id)
```

It's quick with ten rows and slow with ten thousand. **Ask:** how many calls does this make for a large customer?

### 6. The edge is off by one

```python
page = items[start : start + size - 1]
```

Every page is missing its last item. **Ask:** what happens at the first, last and empty case?

### 7. The test checks itself

```python
service.total = Mock(return_value=42)
assert service.total() == 42
```

This passes even if you delete the real code. **Ask:** would this test fail if the feature broke?

### 8. More than you asked for

A small fix arrives with a renamed function, a new helper and a changed default. **Ask:** which lines does the ticket need? Remove the others.

## A one-minute check

- [ ] Does it keep the rule I stated?
- [ ] What if the input is empty, repeated, late or huge?
- [ ] What if it runs twice, or stops halfway?
- [ ] Did it change anything outside the task?
- [ ] Could I explain every line right now?

Practice on the [exercises](../exercises/). Next: [Explaining your work](explaining-your-work.md)

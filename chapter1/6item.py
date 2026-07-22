# Always surround Single Element Tuples with brackets
# there are 4 kinds of tuple literal

first = (1, 2, 3)
second = (1, 2, 3,)
third = 1, 2, 3
fourth = 1, 2, 3,

empty = ()

single_parens = (1,)
single_no_parens = 1,
assert single_parens == single_no_parens

to_refund = calculate_refund(
    get_order_value(user, order.id)
),

print(type(to_refund))

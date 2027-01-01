'''Cat currency changes for a single pass with jan01_feedback_pack.py.'''
def description(s):
    old = 'jan01_explain_990009123>材料，不占负重、可叠 9999。'
    if s.count(old) != 1:
        raise ValueError('unexpected cat description')
    return s.replace(old,old.replace(' 9999',''))


def update(tokens, edit):
    pos = tokens.index((3,'[stack limit]'))
    attach = tokens.index((3,'[attach type]')) + 1
    if tokens[pos+1:] != [(0,9999),(3,'[value]'),(0,1000000)] or tokens[attach] != (6,'[trade]'):
        raise ValueError('unexpected cat definition')
    edit(attach,1,'[free]')
    edit(pos,2)
    edit(pos+3,1,5000000)

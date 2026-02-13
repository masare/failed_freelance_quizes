'''
This program finds the minimum value the expression given can yield
by the insertion of a reasonable left and right parenthesis
'''
def solution(code: str) -> str:
    code_len = len(code) # get code len

    # return code if len is 3, with parenthesis at the start and end
    if code_len == 3:
        return '(' + code + ')'
    
    code_trans = [] # keeps track of possible transforms
    plus_pos = code.index('+') # get midpoint
    left_par_max_pos = plus_pos-1
    right_par_min_pos = plus_pos + 2
    min_code_val = 1000000000000

    # function to update list of possible transformations
    def update_code_trans(ncode, full=True):
        code_trans = []
        ncode = ncode.replace('*','')
        if full:
            code_trans = [ncode]
        else:
            code_trans.append(ncode)

        return code_trans

    for i in range(plus_pos):
        # adjust parenthesis for easy evaluation based on position
        if i == 0:
            l_par = '('
        else:
            l_par = '*('
        n_code = list(code) # make copy of original code formatted to list
        n_code.insert(i, l_par) # insert the left parenthesis
        for j in range(right_par_min_pos+1, code_len+2):
            # adjust parenthesis for easy evaluation based on position
            if j == code_len+1:
                r_par = ')'
            else:
                r_par = ')*'

            # create a new copy of code with left parenthesis already inserted 
            nncode = n_code.copy()
            nncode.insert(j, r_par) # insert right parenthesis
            
            nncode = ''.join(l for l in nncode) # create a string out of the list for evaluation
            val = eval(nncode)
            # print(nncode, '----', val)

            # update best min transform expressions list based on evaluation value
            if val < min_code_val:
                min_code_val = val
                code_trans = update_code_trans(nncode)
            elif val == min_code_val:
                code_trans = update_code_trans(nncode, False)


    return code_trans[0]


if __name__ == '__main__':
    test_cases = ('123+65', '3+5', '456+782', '153+941')
    for a in test_cases:
    # a = '123+65'
        output = solution(a)
        print(output)
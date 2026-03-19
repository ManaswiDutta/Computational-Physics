grp_A = ["India" , "Australia" , "England","Srilanka" ,"Afganistan","Ireland"]
grp_B = ['Pakistan','South Africa' ,'New Zeland','West indies','Bangladesh' ,'Scottland']

match_list = [(i,j) for i in grp_A for j in grp_B]
print("The match list is \n")
print("number of matches:-")
print(len(match_list))
print("list of matches:-")
print(match_list)

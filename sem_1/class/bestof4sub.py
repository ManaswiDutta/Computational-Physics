# input marks
sub1 = int(input("Enter marks obtained in first subject: "))
sub2 = int(input("Enter marks obtained in second subject: "))
sub3 = int(input("Enter marks obtained in third subject: "))
sub4 = int(input("Enter marks obtained in fourth subject: "))
sub5 = int(input("Enter marks obtained in fifth subject: "))


# making list of marks and finding minimum
mark_list = [sub1 , sub2 , sub3 , sub4 , sub5]
index = mark_list.index(min(mark_list))  

# remove mininum
mark_list.pop(index)  #or*** marks_list.remove(min(marks_list))

percent = sum(mark_list)/(len(mark_list))
print("Percentage of your best four subjects is :" , percent)

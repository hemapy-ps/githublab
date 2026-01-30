#-------------------------------------------------------------------------------
# Name:        module2
# Purpose:
#
# Author:      yuvam
#
# Created:     17/10/2022
# Copyright:   (c) yuvam 2022
# Licence:     <your licence>
#-------------------------------------------------------------------------------

def main():
    pass

if __name__ == '__main__':
    main()
#character count
message = 'You are learning python course'
count = {}
for char in message:
    count.setdefault(char, 0)
    count[char] = count[char] + 1
print(count)
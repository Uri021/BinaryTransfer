def  decimal_to_bin(bit_width,decimal):
     binary = bin(decimal)[2:]
     if len(binary) < bit_width:
          binary = binary.zfill(bit_width)
     else:
          binary = binary[:bit_width]
     return binary

def apply_twos_complement(binary,bit_width):
     inverted =''.join(['1' if bin=='0' else '0' for bin in binary]) 
     inverted_decimal = int(inverted,base=2)+1
     return decimal_to_bin(bit_width,inverted_decimal)

def main(N,bit_width):
    
    print(apply_twos_complement(decimal_to_bin(bit_width,N),bit_width))

if __name__ =="__main__":
       try:
        N = int(input("Enter a positive decimal number: "))
        if N <= 0:
            print("The value is not positive")
        else:
            try:
                bit_width = int(input("Enter the bit width: "))
                if bit_width <= 0:
                    print("The bit length isn't bigger than 0")
                else:
                    main(N, bit_width)
            except ValueError:
                print("The bit width must be an integer")
       except ValueError:
        print("N must be an integer")
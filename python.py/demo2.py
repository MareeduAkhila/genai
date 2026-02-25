input_tokens = int(input("enter the total no.of input_tokens: "))
output_tokens =int(input("enter the total no.of output_tokens : "))
cost_of_1000_tokens = 0.002
total_number_of_tokens = input_tokens + output_tokens
cost_of_tokens = (total_number_of_tokens/100)*cost_of_1000_tokens
print("cost of tokens = ",cost_of_tokens)
print("total no.of tokens: ",total_number_of_tokens)

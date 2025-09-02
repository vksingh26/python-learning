import time
def prepare_tea():
    start_time = time.time()
    tea_pan = input('Have a get a tea pan ? :')
    tea_pan_on_stove = input('Have you put tea pan on stove ? : ')
    water = input('Enter 100ml of water : ')
    milk = input('Enter 100ml of milk : ')
    tea_powder = input('Add two tea spoon of tea powder : ')
    sugar = input('Add three spoon of sugar : ')
    if not tea_powder == '2' or not sugar == '3':
        print(f'you have entered wrong tea powder/sugar powder quantity {tea_powder,  sugar}')
        start_again = bool(input('Do you want to start tea preparation again ? '))
        if start_again:
            prepare_tea()
            return
        else:
            return
    end_time = time.time()
    total_time = end_time - start_time
    print('Wait for sometime and your tea will be ready!')
    time.sleep(2)
    print(f'Tada! your tea is ready in {total_time + 2}')

if __name__ == '__main__':
    prepare_tea()
import streamlit as st

st.title("Calculator App")

num1 = st.number_input('Enter the first number')
num2 = st.number_input('Enter the second number')

selection = st.selectbox(
    'Operation',
    ['Addition', 'Subtraction', 'Multiplication', 'Division']
)

if st.button('Calculate'):
    if selection == 'Addition':
        result = num1 + num2
    elif selection == 'Subtraction':
        result = num1 - num2
    elif selection == 'Multiplication':
        result = num1 * num2
    elif selection == 'Division':
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero")
            result = None

    if result is not None:
        st.success(f"Result: {result}") 





    

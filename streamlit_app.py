# import the streamlit library
import streamlit as st

# give a title to our app
st.title('mini calculator')
#Take Input
n1 = st.number_input("enter n1")
n2 = st.number_input("enter n2")
action = st.radio('select your action:',
                  ('sum','sub','Mu1','div'),horizontal=True)  

if(action == 'sum'):
    ans = n1 + n2
    st.success("sum is {}.".format(ans)) 
if(action == 'sub'):
    ans = n1 - n2
    st.success("subtraction is {}.".format(ans))
if(action == 'Mu1'):
    ans = n1 * n2 
    st.success("multiplication is {} .".format(ans))    
if(action == 'div'):
    ans = n1 / n2
    st.success("division is {}.".format(ans))     
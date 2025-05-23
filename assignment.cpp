#include<iostream>
using namespace std;
struct node
{
    string name,phone;
    int price;
    node *next;
};

class Expense{
    public:
    node *head;
    
    Expense() : head(NULL){}

    void add(string name, int price, string phone){
        node *newnode = new node();
        newnode->name = name;
        newnode->price = price;
        newnode->phone = phone;
        newnode->next = NULL;

        if(head == NULL){
            head = newnode;
        }
        else{
            node *temp = head;
            while(temp->next != NULL){
                temp = temp->next;
            } 
            temp->next = newnode;  
        }
    }

    void view(){
        node *temp = head;
        if(temp == NULL){
            cout<<"No data";
        }
        else{
            cout<<"Name\t\tPrice\t\tMobile no."<<endl;;
            while(temp != NULL){
                cout<<temp->name<<"\t\t"<<temp -> price<<"\t\t"<<temp->phone<<endl;
                temp = temp -> next;
            }
        }
    }

    void report(int c){
        node *temp = head;
        int t = 0;
        while(temp != NULL){
            t += temp->price;
            temp =temp -> next;
        }
        if(c == 1){
            cout<<"Weekly report \t"<<t<<endl;
        }
        else if(c==2){
            cout<<"Monthly report \t"<<t<<endl;
        }
        else{
            cout<<"Invalid input"<<endl;
        }
    }
};

int main()
{
    Expense e;
    int a = -1;
    while(a != 0){
        cout << "\n********* MENU *********"<<endl;
        cout << "Enter 1 to add expense"<<endl;
        cout << "Enter 2 to view expenses"<<endl;
        cout << "Enter 3 to see report"<<endl;
        cout << "Enter 0 to exit"<<endl;
        cin >> a;
        
        if(a == 1){
            string name, num;
            int prod, b;
            cout<<"How many products you want to enter"<<endl;
            cin>>b;
            for(int i =1; i<=b; i++ ){
                cout<<"Enter product name:  ";
                cin>>name;
                cout<<"Enter product price:  ";
                cin>>prod;
                cout<<"Enter mobile number:  ";
                cin>>num;
                e.add(name,prod,num);
            }
            
        }
        else if (a == 2)
        {
            e.view();
        }
        else if (a == 3)
        {
            int a;
            cout<<"Enter 1 for weekly report and 2 for monthly report:  ";
            cin>>a;
            e.report(a);
        }
        else{
            cout<<"Invalid ";
        } 
    }
return 0;
}

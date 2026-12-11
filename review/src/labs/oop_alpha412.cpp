#include<iostream>
using namespace std;
class Alpha
{
    int x,y;
public:
    Alpha();//constructor
    Alpha(int,int);//constructor with arguments
    void show()
    {
        cout<<"First value "<<x;
        cout<<"\n Second value "<<y<<endl;
    }
};
Alpha::Alpha()
{
    x=0;
    y=0;
}
Alpha::Alpha(int a, int b)
{
    x=a-b;
    y=a+b;
}
int main()
{
    Alpha obj1;
    Alpha obj2(1,2);
    obj1.show();
    obj2.show();
    return 0;
}

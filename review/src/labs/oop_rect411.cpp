#include <iostream>
using namespace std;
class Rectangle
{
    int width, height;
public:
    Rectangle()
    {
        width=1;
        height=2;
    }
    void set_values (int,int);
    int area()
    {
        return width*height;
    }
};
void Rectangle::set_values (int x, int y)
{
    width = x;
    height = y;
}
int main ()
{
    Rectangle rect,rect1;
    rect.set_values (3,4);
    cout << "area: " << rect.area()<<endl;
    cout << "area: " << rect1.area();
    return 0;
}

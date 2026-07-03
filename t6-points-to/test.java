
class T {
  void m() {
    A x = new A();
    A y = new A();
    x.f = y;
    A z = x.f;
    A xx;
    xx = y;
  }
}

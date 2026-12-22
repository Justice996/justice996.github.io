# 双端队列

双端队列（double-ended queue，简称 deque）的两端都能添加和移除元素。这样一来，既能像队列一样先进先出，也能像栈一样后进先出。

## 用双端队列保存撤销记录

假设一个编辑器只能保留一定数量的操作记录。

- 用户完成一次操作，编辑器就把这条记录放到队尾。
- 用户点击“撤销”，编辑器就从队尾取出最近的一条记录。
- 记录数超过上限时，编辑器从队首移除最早的一条记录。

## 用 JavaScript 实现双端队列

```js
/****
  * 创建deque类
  * 
 */
class Deque{
  constructor(){
    this.count = 0; // 队列中元素的数量
    this.lowestCount = 0; // lowestCount用于跟踪队列中第一个元素的索引  
    this.items = {};  // 存储队列元素的对象
  }
    // toString方法，将队列中的元素转化为字符串返回  
  toString(){
    if(this.isEmpty()){
      return '';
    }
     // 初始化字符串为第一个元素  
    let objString = `${this.items[this.lowestCount]}`;
       // 遍历队列中的其他元素，添加到字符串中  
    for (let i = this.lowestCount+1; i < this.count; i++) {
      objString = `${objString},${this.items[i]}`
    }
    return objString;
  }
    // 检查队列是否为空
  isEmpty(){
    return this.size() ===0;
  }
  //队列中有多少元素
  size(){
    return this.count - this.lowestCount;
  }
  addBack(element){
    //往队列尾部插入数据
    this.items[this.count] = element;
    this.count++;
  }
  addFront(element) {
    //往队列前端插入数据
    if(this.isEmpty()){
      this.addBack(element);
    }else if (this.lowestCount>0){
      this.lowestCount--;
      this.items[this.lowestCount]=element;
    }else{
      for(let i = this.count; i>0;i--){
        this.items[i] = this.items[i-1];
      }
      this.count++;
      this.lowestCount = 0;
      this.items[0] = element;
    }
  }
  removeFront(){
    //移除前端第一条数据
    if(this.isEmpty()){
      return undefined;
    }
    const result = this.items[this.lowestCount];
    delete this.items[this.lowestCount];
    this.lowestCount++;
    return result;
  }
  removeBack(){
    // 移除队列中最后一条数据
    if(this.isEmpty()){
      return undefined;
    }
    console.log(this.lowestCount);
    const result = this.items[this.count - 1];
    delete this.items[this.count - 1];
    this.count--;
    return result;
  }
}
 const deque = new Deque();
 console.log(deque.isEmpty());  // true
 deque.addBack('John');
 deque.addBack('Jack');
console.log(deque.toString());  // John,Jack
deque.addBack('caday');
console.log(deque.toString());   // John,Jack,caday
console.log(deque.size()); // 3
console.log(deque.isEmpty());  // false
console.log(deque.toString());  // Jack,caday
deque.removeFront();
console.log(deque.removeBack());  // caday
console.log(deque.toString()); // Jack
deque.addFront('John');
console.log(deque.toString());  // John,Jack
console.log(deque.size());   // 2
```

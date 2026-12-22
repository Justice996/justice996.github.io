# 循环队列与击鼓传花

玩击鼓传花时，大家围成一圈，依次把花传给身边的人。鼓声一停，花在谁手里，谁就退出。这样一轮轮玩下去，最后留下的人获胜。

## 用队列模拟游戏

我沿用了之前写的队列，在后面加了一个 `hotPotato` 函数。

每传一次花，就把队首的人移到队尾。传够指定的次数后，让这时排在队首的人出局。重复这个过程，直到队列里只剩一个人。

```javascript
  /***
   * 创建队列
  */
 class Queue{
  constructor(){
    this.count = 0;
    this.lowestCount = 0;
    this.items = {};
  }
  // 向队列添加元素
  enqueue(element){
    this.items[this.count] = element;
    this.count++;
  }
  // 删除队列元素
  dequeue(){
    if(this.isEmpty()){
      return undefined;
    }
    const result = this.items[this.lowestCount];
    delete this.items[this.lowestCount];
    this.lowestCount++;
    return result;
  }
  // 查看队头元素
  peek(){
    if(this.isEmpty()){
      return undefined;
    }
    return this.items[this.lowestCount];
  }
  // 检查队列是否为空
  isEmpty(){
    return this.size() ===0;
  }
  //队列中有多少元素
  size(){
    return this.count - this.lowestCount;
  }
  //清空队列
  claer(){
    this.count = 0;
    this.lowestCount = 0;
    this.items = {};
  }
  toString(){
    if(this.isEmpty()){
      return '';
    }
    let objString = `${this.items[this.lowestCount]}`;
    for (let i = this.lowestCount+1; i < this.count; i++) {
      objString = `${objString},${this.items[i]}`
    }
    return objString;
  }
 }
/***
 * 实现击鼓传花游戏
*/
function hotPotato(elementsList,num){
  const queue = new Queue();
  const elimitatedList = []; //被淘汰列表

  for(let i =0;i<elementsList.length;i++){
    queue.enqueue(elementsList[i]); //将所有人加入队列
  }
//开始游戏 只剩一个人的时候游戏结束
  while (queue.size()>1) {
    for(let i =0;i<num;i++){
      console.log(i);
      queue.enqueue(queue.dequeue()); // 将没有被淘汰的再次插入队尾
    }
    elimitatedList.push(queue.dequeue()); //淘汰的列表
  }

  return {
    eliminated:elimitatedList,
    winner:queue.dequeue() //队列中只剩一个的时候就是获胜者
  }
}
const names = ['John', 'Jack','Camila', 'Ingrid', 'Carl'];
    const result = hotPotato(names, 7);
    console.log(result);
    result.eliminated.forEach(name => {
      console.log(`${name}在击鼓传花游戏中被淘汰。`);
    });

    console.log(`胜利者： ${result.winner}`);
```

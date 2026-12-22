# 用 JavaScript 理解面向切面编程（AOP）

有些逻辑要在核心函数执行前后运行，又不想把它们都塞进函数里。这时可以把前后的操作单独写出来，再跟核心函数组合。

下面这个例子里，`test` 本身只输出 2。`before` 和 `after` 分别在它前后输出 1 和 3。

```js
Function.prototype.before  = function (beforeFn){
  console.log(this)
  var _this=this;
  return function (){//中间函数
    beforeFn();
    _this();

  }
}
Function.prototype.after  = function (afterFn){
  var _this =this;
  return function (){
    _this();//中间函数
    afterFn();
  }
}
//核心代码
function test(){
  console.log(2);
}

test=test.before(function(){
  console.log(1)
}).after(function(){
  console.log(3)
})

test();
```

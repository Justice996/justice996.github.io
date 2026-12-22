# 递归

折腾了好几天，终于觉得自己有点懂递归了。趁现在还记得，试着用自己的话讲一遍。

## 函数调用自己时，上一层去哪儿了？

我之前一直想不通，函数出栈时，代码里调用自己的那一行是不是就消失了？有时我又觉得，既然回到了这一行，岂不是还要再调一遍自己？

先看看普通的嵌套调用。

1. 外层函数执行到调用另一个函数的地方，先停下来。
2. 调用栈保留着外层函数的执行上下文，记得它停在了哪里。
3. 内层函数开始执行。
4. 内层函数返回，外层函数拿到返回值，接着往下执行。

递归也是这个过程，只不过内外两层调用的是同一个函数。每次调用都有自己的参数和局部变量。

**我之前卡在了“返回”这一步。** 回到上一层时，那次调用已经有了结果。上一层会用这个结果继续计算，调用后面还有代码的话，也会接着执行。

## 什么时候停下来？

每次递归都把问题缩小一点，直到碰到可以直接给出答案的情况。这就是终止条件。接下来，结果再一层层往回传。

> 要理解递归，首先要理解递归。

把这句话写成 JavaScript，大概是下面这样。

```javascript
function understandRecursion(doIunderstandRecursion) {
  const recursionAnswer = confirm('Do you understand recursion? ');
  if (recursionAnswer === true) { // 基线条件或停止点
    return true;
  }
  understandRecursion(recursionAnswer); // 递归调用
}
```

## 阶乘

以 5 的阶乘为例，`5! = 5 × 4 × 3 × 2 × 1 = 120`。

### 迭代写法

```javascript
function factorialIterative(number) {
  if (number < 0) return undefined;
  let total = 1;
  for (let n = number; n > 1; n--) {
    total = total * n;
  }
  return total;
}
console.log(factorialIterative(5)); // 120
```

### 递归写法

```javascript
function factorial(n) {
  if (n === 1 || n === 0) { // 基线条件
    return 1;
  }
  return n * factorial(n -1); // 递归调用
}
console.log(factorial(5)); // 120
// 5*4*3*2*1
// factorial(5) = 5*factorial(4) //120
// factorial(4) = 4*factorial(3) //24
// factorial(3) = 3*factorial(2) //6
// factorial(2) = 2*factorial(1) //2
// factorial(1)=1
```

计算 `5!` 时，当前这层要先等 `4!` 的结果。每往下一层，调用栈里就多一条记录。等到最里面那层给出答案，外面的乘法才能依次算完。

## 斐波那契数列

- 第 0 项为 0。
- 第 1 项和第 2 项都为 1。
- 从第 3 项起，每一项都等于前两项之和，即 `F(n) = F(n - 1) + F(n - 2)`。

### 用循环计算

```javascript
function fibonacciIterative(n) {
  if (n < 1) return 0;
  if (n <= 2) return 1;

  let fibNMinus2 = 0;
  let fibNMinus1 = 1;
  let fibN = n;
  for (let i = 2; i <= n; i++) { // n >= 2
    fibN = fibNMinus1 + fibNMinus2; // f(n-1) + f(n-2)
    fibNMinus2 = fibNMinus1;
    fibNMinus1 = fibN;
  }
  return fibN;
}
```

### 用递归计算

```javascript
function fibonacci(n){
  if (n < 1) return 0; // {1}
  if (n <= 2) return 1; // {2}
  return fibonacci(n -1) + fibonacci(n -2); // {3}
}
```

### 用记忆化减少重复计算

```javascript
function fibonacciMemoization(n) {
  const memo = [0, 1]; // 声明了一个memo数组来缓存所有的计算结果
  const fibonacci = (n) => {
    if (memo[n] != null) return memo[n]; // 如果结果已经被计算了，我们就返回它
    return memo[n] = fibonacci(n -1, memo) + fibonacci(n -2, memo); // 否则计算该结果并将它加入缓存
  };
  return fibonacci;
}
```

## 九九乘法表

### 循环版本

```javascript
for (let i = 1; i <= 9;i++) {
  let str='';
  for (let j = 1; j <=i; j++) {

    str+=`${j}x${i}=${i*j}`+' '
  }
  console.log(str);
}
```

### 递归版本

```javascript
function cf(m=9){
  if(m==1){
    console.log('1*1=1');
  }else{
    let str='';
    for (let i =1; i <= m; i++) {
      str+=`${i}*${m}=${m*i}`+' ';
    }
    cf(m-1);
    console.log(str);
  }
}
cf();
```

## 迭代还是递归？

对比上面的几个例子，递归写法往往更接近问题的定义，读起来也更容易。代价是每一层都可能需要额外的栈空间，有些写法还会重复计算。

比如斐波那契数列，同一项可能被反复求值。把算过的结果记下来，就能省掉不少工作。写到这里，我觉得比起笼统地说“递归慢”，更值得看的是哪些计算重复了、调用栈会有多深。

# Vue 2 中的 $forceUpdate

## 它会更新什么？

Vue 文档里有这样一段说明。

> 迫使 Vue 实例重新渲染。注意它仅仅影响实例本身和插入插槽内容的子组件，而不是所有子组件。

调用 `$forceUpdate()` 后，Vue 会让当前实例重新执行渲染函数，用最新的数据更新视图。组件不会因此被销毁、重新创建。

从生命周期来看，这次更新会经过 `beforeUpdate` 和 `updated`。

## 什么情况下会想到用它？

碰到“数据已经变了，页面还是老样子”时，我会先检查两件事。

1. 这个属性有没有在 `data` 中声明？
2. 对象嵌套很深时，实际修改的那个属性有没有被 Vue 侦测到？

如果某个值没有参与响应式更新，调用 `$forceUpdate()` 可以让视图重新读取它。下一次再改这个值，仍然可能遇到同样的问题。

## 参考资料

- [$forceUpdate 的使用详解](https://blog.csdn.net/muzidigbig/article/details/124247215)
- [Vue 中 $forceUpdate 的使用解析](https://www.ibashu.cn/news/show_306296.html)

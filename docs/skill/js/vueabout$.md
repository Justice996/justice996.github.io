# Vue 2 中以 _ 或 $ 开头的属性怎么访问？

在 `data` 里定义的属性，如果名称以 `_` 或 `$` 开头，Vue 不会把它直接代理到实例上，以免和内置属性或 API 冲突。

比如，属性名为 `_property` 时，可以通过 `vm.$data._property` 访问。下面的例子里，模板和方法都通过 `$data` 读写 `$test`。

```
<div id="app">
	<div v-if="$data.$test== 1"><div>
	<button @click="click"></button>
<div>

<script>
new Vue({
	e:'#app',
	data:{
		$test:0
	},
	methods:{
		click(){
			this.$data.$test = 1
		}
	}
})
</script>
```

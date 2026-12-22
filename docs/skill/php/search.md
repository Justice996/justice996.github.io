# Laravel 模型关联中的外键

看关联关系时，我先看外键在哪张表里。

- `hasOne` 和 `hasMany` 分别表示一对一和一对多。外键在关联模型对应的表里。
- 从反方向看，使用 `belongsTo` 的一方持有外键。

下面摘录的是 `hasOne` 的写法，关联表里的 `user_id` 对应当前模型的 `id`。

```php
/*
 * 关联表 一对多
 * has_one（或has_many）:外键在子关联对象中
 *
 * belongsto 外键在你父联对象中

 */public function Cshangdetail()

    return $this->hasOne('Cshangdetail',  'user_id','id');
}
```

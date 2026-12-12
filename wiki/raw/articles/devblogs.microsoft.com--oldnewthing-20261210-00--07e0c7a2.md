---
title: "What happens when you set a local value on a XAML property that has a binding?"
url: "https://devblogs.microsoft.com/oldnewthing/20261210-00/?p=112942/"
fetched_at: 2026-12-12T10:00:18.360698+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# What happens when you set a local value on a XAML property that has a binding?

Source: https://devblogs.microsoft.com/oldnewthing/20261210-00/?p=112942/

After you create a XAML binding (either a classic metadata-based binding via
{Binding}
or a compile-time binding via
{x:Bind}
), if you set an explicit local value on the bound property, that local value overwrites the binding.
Sort of.
The catch is that your explicitly-set local value might later be overwritten when the binding re-triggers.
There are six cases. The binding could be XAML classic binding (
{Binding Mode=...}
) or a compile-time binding (
{x:Bind Mode=...}
). And the binding mode could be
OneTime
,
OneWay
, or
TwoWay
.
Let’s start with XAML classic binding.
When you assign a local value to a property, that local value becomes the value of a property.
For a classic one-time binding, setting the local value overwrites the value set by the one-time binding and removes the existing binding. (Not that you can tell because a one-time binding won’t try to update the property anyway.)¹
For a classic one-way binding, setting the local value overwrites the value set by the one-way binding and removes the existing binding. Any changes to the binding target (as signaled by the
Property­Changed
event) will no longer be reflected in the property.
For a classic two-way binding, setting the local value overwrites the value set by the two-way binding but
does not remove the binding
. Any changes to the binding target (as signaled by the
Property­Changed
event) will overwrite your local value with the binding target. The reverse binding also remains in effect: Changes to the property will be written to the binding target.
The tricky case is the classic two-way binding: Writing a local value does not remove the binding, so your local value will get overwritten by the binding the next time the binding target changes.
You can call
ClearValue()
to remove a classic binding. The call to
ClearValue()
is done for you if the existing binding is one-time or one-way, but for two-way bindings, you have to clear it yourself.
Okay, so that’s classic XAML binding. What about
x:Bind
compile-time binding?
The case of
x:Bind
is simpler. Setting a local value has no effect on
x:Bind
. The compile-time binding remains active. Calling
ClearValue()
has no effect on compile-time bindings.
This makes sense if you understand how
x:Bind
works: When you use
x:Bind
, the XAML compiler generates code into your project to perform the bindings. It doesn’t use the classic binding system, so XAML doesn’t know about them. As far as the XAML framework is concerned, it looks like you just wrote a bunch of code to manually synchronize values between the element property and the binding target. Which you sort of did. You just had the XAML compiler write it for you. The XAML framework doesn’t know who wrote the code. It just sees calls to set properties, read properties, and subscribe to property change events.
Okay, so now we can fill out the table with rows and columns.
Mechanism
Set local value
ClearValue
{Binding Mode=OneTime}
Clears binding
Clears binding
{Binding Mode=OneWay}
Clears binding
Clears binding
{Binding Mode=TwoWay}
Binding remains active
Clears binding
{x:Bind} (all modes)
Binding remains active
Binding remains active
¹ If you can’t tell, then how do I know that it actually got remoted? Because you can call
Get­Binding­Expression
to retrieve the currently active classic binding, and if it returns
null
, then no classic binding is active.

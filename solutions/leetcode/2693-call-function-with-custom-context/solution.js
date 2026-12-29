Function.prototype.callPolyfill = function(context, ...args) {
    return Reflect.apply(this, context, args);
};

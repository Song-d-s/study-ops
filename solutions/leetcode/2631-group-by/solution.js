Array.prototype.groupBy = function(fn) {
    const groups = Object.create(null);
    for (const item of this) {
        const key = fn(item);
        if (!groups[key]) groups[key] = [];
        groups[key].push(item);
    }
    return groups;
};

var filter = function(arr, fn) {
    const kept = [];
    for (let i = 0; i < arr.length; i++) {
        if (fn(arr[i], i)) kept.push(arr[i]);
    }
    return kept;
};

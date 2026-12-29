var compactObject = function(obj) {
    if (Array.isArray(obj)) return obj.filter(Boolean).map(compactObject);
    if (obj && typeof obj === 'object') {
        return Object.fromEntries(Object.entries(obj).filter(([k,v]) => v).map(([k,v]) => [k,compactObject(v)]));
    }
    return obj;
};

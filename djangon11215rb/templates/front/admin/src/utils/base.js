const base = {
    get() {
        return {
            url : "http://localhost:8080/djangon11215rb/",
            name: "djangon11215rb",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "基于AES的文件夹加密解密系统的设计与实现"
        } 
    }
}
export default base

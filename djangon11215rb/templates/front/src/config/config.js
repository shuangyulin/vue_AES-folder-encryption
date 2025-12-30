export default {
	baseUrl: 'http://localhost:8080/djangon11215rb/',
	name: '/djangon11215rb',
	indexNav: [
		{
			name: '新闻公告',
			url: '/index/news'
		},
	],
	cateList: [
		{
			name: '文件夹',
			refTable: 'leixing',
			refColumn: 'leixing',
		},
		{
			name: '新闻公告',
			refTable: 'newstype',
			refColumn: 'typename',
		},
	]
}

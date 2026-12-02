import {
  Card,
  CardAction,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

import { Input } from "@/components/ui/input"


export function ConfigSet(){
    return ( 
        <Card className="dark">
        <CardHeader>
            <CardTitle>设置</CardTitle>
            <CardDescription>DeepSeek</CardDescription>
            <CardAction>Card Action</CardAction>
        </CardHeader>
        <div className="grid grid-cols-3">
            <CardContent>
                <p>BaseURL</p>
                <Input />
            </CardContent>
            <CardContent >
                <p>每个会话最大对话次数</p>
                <Input />
            </CardContent>
            <CardContent>
                <p>每轮对话最大Token数</p>
                <Input />
            </CardContent>
            <CardContent>
                <p>最大连续对话次数</p>
                <Input />
            </CardContent>
            <CardContent>
                <p>每个会话最大对话次数</p>
                <Input />
            </CardContent>
            <CardContent>
                <p>IntervalTime</p>
                <Input />
            </CardContent>
            <CardContent>
                <p>RestTime</p>
                <Input />
            </CardContent>
        </div>
        <CardFooter>
            <p>Card Footer</p>
        </CardFooter>
        </Card>
    );
}
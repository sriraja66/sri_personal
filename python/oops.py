class to_do_lists:
    def __init__(self):
        self.to_do_list = []
    def add_task (self,id,task):
        new_dict = {"id" : id,"task" : task ,"Status":"Pending" }
        self.to_do_list.append(new_dict)
    def view_task (self):
        for i in self.to_do_list:
            return i
    def delete_task (self,task_id):
        for i in self.to_do_list:
            if i["id"] == task_id:
                self.to_do_list.pop(i)
                
    def mark_complete (self , task_id):
        for i in self.to_do_list:
            if i["id"] == task_id:
                i["Status"] = "complete"
                
    def filter_completed (self):
        for i in self.to_do_list:
            if i["Status"] == "complete":
                return i
a = to_do_lists()
a.add_task(1, "to study about data structure")
# b=to_do_lists()
# b.add_task(2,"I will make some drawing")
# a.view_task()
a.mark_complete(1)

print(a.filter_completed())
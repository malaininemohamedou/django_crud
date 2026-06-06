# 📚 Learn Django - Student CRUD Application

A beginner-friendly project to learn Django by building a Student Management CRUD (Create, Read, Update, Delete) application.

## 🎯 Learning Objectives

- ✅ Understand Django's MVT (Model-View-Template) architecture
- ✅ Create database models
- ✅ Work with Django forms
- ✅ Handle URLs and views
- ✅ Master the template system
- ✅ Perform database migrations
- ✅ Apply modern CSS styling

## 📝 Django Concepts Learned

### 1. **Models** (`models.py`)
```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()

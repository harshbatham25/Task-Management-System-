#!/usr/bin/env python3
"""
Task Management CLI Tool
Interact with the Task Management API via command-line interface
"""

import click
import requests
from datetime import datetime
from tabulate import tabulate

# API Base URL
API_BASE_URL = "http://localhost:5000"


@click.group()
def cli():
    """Task Management CLI - Manage your tasks from the command line"""
    pass


@cli.command(name='add')
@click.option('--title', '-t', required=True, help='Task title')
@click.option('--description', '-d', default='Not Defined', help='Task description')
@click.option('--priority', '-p', type=click.Choice(['low', 'medium', 'high']), default='medium', help='Task priority')
@click.option('--due-date', '-dd', required=True, help='Due date (ISO format: YYYY-MM-DDTHH:MM:SS)')
def add(title, description, priority, due_date):
    """Add a new task"""
    try:
        # Validate date format
        datetime.fromisoformat(due_date)
        
        data = {
            'title': title,
            'description': description,
            'priority': priority,
            'due_date': due_date
        }
        
        response = requests.post(f"{API_BASE_URL}/add_tasks", json=data)
        
        if response.status_code == 201:
            result = response.json()
            click.echo(click.style(f"✓ {result['message']}", fg='green'))
            click.echo(f"Task ID: {result['task_id']}")
        else:
            error = response.json().get('error', 'Unknown error')
            click.echo(click.style(f"✗ Error: {error}", fg='red'))
    except ValueError:
        click.echo(click.style("✗ Invalid date format. Use ISO format: YYYY-MM-DDTHH:MM:SS", fg='red'))
    except requests.exceptions.ConnectionError:
        click.echo(click.style("✗ Error: Cannot connect to API. Make sure the server is running.", fg='red'))


@cli.command(name='list')
@click.option('--id', '-i', type=int, help='Filter by task ID')
@click.option('--status', '-s', type=click.Choice(['pending', 'completed', 'in process']), help='Filter by status')
@click.option('--priority', '-p', type=click.Choice(['low', 'medium', 'high']), help='Filter by priority')
@click.option('--title', '-t', help='Search by title')
def list_tasks(id, status, priority, title):
    """List all tasks or filter by criteria"""
    try:
        params = {}
        if id:
            params['id'] = id
        if status:
            params['status'] = status
        if priority:
            params['priority'] = priority
        if title:
            params['title'] = title
        
        response = requests.get(f"{API_BASE_URL}/get_tasks", params=params)
        
        if response.status_code == 200:
            tasks = response.json()
            
            if not tasks:
                click.echo(click.style("No tasks found.", fg='yellow'))
                return
            
            # Prepare data for table display
            table_data = []
            for task in tasks:
                table_data.append([
                    task['id'],
                    task['title'][:30] + '...' if len(task['title']) > 30 else task['title'],
                    task['description'][:40] + '...' if task['description'] and len(task['description']) > 40 else (task['description'] or ''),
                    task['status'],
                    task['priority'],
                    task['created_date'][:19] if task['created_date'] else '',
                    task['due_date'][:19] if task['due_date'] else ''
                ])
            
            headers = ['ID', 'Title', 'Description', 'Status', 'Priority', 'Created', 'Due Date']
            click.echo(tabulate(table_data, headers=headers, tablefmt='grid'))
            click.echo(f"\nTotal tasks: {len(tasks)}")
        else:
            error = response.json().get('error', 'Unknown error')
            click.echo(click.style(f"✗ Error: {error}", fg='red'))
    except requests.exceptions.ConnectionError:
        click.echo(click.style("✗ Error: Cannot connect to API. Make sure the server is running.", fg='red'))


@cli.command(name='update')
@click.argument('task_id', type=int)
@click.option('--title', '-t', help='Update task title')
@click.option('--description', '-d', help='Update task description')
@click.option('--status', '-s', type=click.Choice(['pending', 'completed', 'in process']), help='Update status')
@click.option('--priority', '-p', type=click.Choice(['low', 'medium', 'high']), help='Update priority')
@click.option('--due-date', '-dd', help='Update due date (ISO format)')
def update(task_id, title, description, status, priority, due_date):
    """Update an existing task by ID"""
    try:
        data = {}
        if title:
            data['title'] = title
        if description:
            data['description'] = description
        if status:
            data['status'] = status
        if priority:
            data['priority'] = priority
        if due_date:
            # Validate date format
            datetime.fromisoformat(due_date)
            data['due_date'] = due_date
        
        if not data:
            click.echo(click.style("✗ No fields to update. Use --help to see available options.", fg='yellow'))
            return
        
        response = requests.put(f"{API_BASE_URL}/update_tasks/{task_id}", json=data)
        
        if response.status_code == 200:
            task = response.json()
            click.echo(click.style(f"✓ Task {task_id} updated successfully", fg='green'))
            
            # Display updated task
            click.echo("\nUpdated Task:")
            click.echo(f"  Title: {task['title']}")
            click.echo(f"  Description: {task['description']}")
            click.echo(f"  Status: {task['status']}")
            click.echo(f"  Priority: {task['priority']}")
            click.echo(f"  Due Date: {task['due_date']}")
        elif response.status_code == 404:
            click.echo(click.style(f"✗ Task with ID {task_id} not found", fg='red'))
        else:
            error = response.json().get('error', 'Unknown error')
            click.echo(click.style(f"✗ Error: {error}", fg='red'))
    except ValueError:
        click.echo(click.style("✗ Invalid date format. Use ISO format: YYYY-MM-DDTHH:MM:SS", fg='red'))
    except requests.exceptions.ConnectionError:
        click.echo(click.style("✗ Error: Cannot connect to API. Make sure the server is running.", fg='red'))


@cli.command(name='delete')
@click.argument('task_ids', nargs=-1, type=int, required=True)
def delete_tasks(task_ids):
    """Delete one or more tasks by ID(s)"""
    # Confirmation prompt
    if not click.confirm('Are you sure you want to delete the task(s)?'):
        click.echo(click.style("Deletion cancelled.", fg='yellow'))
        return
    
    try:
        data = {
            'ids': list(task_ids)
        }
        
        response = requests.delete(f"{API_BASE_URL}/rm_tasks", json=data)
        
        if response.status_code == 200:
            result = response.json()
            click.echo(click.style(f"✓ {result['message']}", fg='green'))
        else:
            error = response.json().get('error', 'Unknown error')
            click.echo(click.style(f"✗ Error: {error}", fg='red'))
    except requests.exceptions.ConnectionError:
        click.echo(click.style("✗ Error: Cannot connect to API. Make sure the server is running.", fg='red'))


@cli.command(name='view')
@click.argument('task_id', type=int)
def view(task_id):
    """View detailed information about a specific task"""
    try:
        response = requests.get(f"{API_BASE_URL}/get_tasks", params={'id': task_id})
        
        if response.status_code == 200:
            tasks = response.json()
            
            if not tasks:
                click.echo(click.style(f"✗ Task with ID {task_id} not found", fg='red'))
                return
            
            task = tasks[0]
            
            # Display task details
            click.echo(click.style("\n" + "="*50, fg='cyan'))
            click.echo(click.style(f"Task ID: {task['id']}", fg='cyan', bold=True))
            click.echo(click.style("="*50, fg='cyan'))
            click.echo(f"\n{'Title:':<15} {task['title']}")
            click.echo(f"{'Description:':<15} {task['description'] or 'N/A'}")
            click.echo(f"{'Status:':<15} {task['status']}")
            click.echo(f"{'Priority:':<15} {task['priority']}")
            click.echo(f"{'Created:':<15} {task['created_date'][:19] if task['created_date'] else 'N/A'}")
            click.echo(f"{'Due Date:':<15} {task['due_date'][:19] if task['due_date'] else 'N/A'}")
            click.echo(click.style("="*50 + "\n", fg='cyan'))
        else:
            error = response.json().get('error', 'Unknown error')
            click.echo(click.style(f"✗ Error: {error}", fg='red'))
    except requests.exceptions.ConnectionError:
        click.echo(click.style("✗ Error: Cannot connect to API. Make sure the server is running.", fg='red'))


if __name__ == '__main__':
    cli()
